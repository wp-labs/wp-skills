# 日志规范

- 日志内容信息采用 `key=value` 格式。
- `value` 必须用双引号扩起，当 `value` 为空值时直接使用两个连续双引号 `""`。
- 字段之间以空格分隔。
- 日志字符编码统一为 `utf-8` 格式。

## 日志类型

类型根据具体功能划分，所有类型日志字段全部一致。

### 认证日志

```text
dev_type="31" dev_ver="v3.262209.30518_SAG.1" time="2023-01-31 13:54:15" dev_name="NSAG" pri="6" dev_ip="10.8.214.104" log_type="110399" vsys_id="" vsys_name="default" name="用户登录" oper="login" account="admin" src_ip="10.53.81.110" oper_result="成功" msg="用户登录"
```

### 访问日志

```text
dev_type="31" dev_ver="v3.262209.30518_SAG.1" time="2023-01-31 14:21:55" dev_name="NSAG" pri="6" dev_ip="10.8.214.104" log_type="110199" vsys_id="" vsys_name="default" name="单点登录" oper="sso" account="admin" src_ip="10.53.81.110" oper_result="成功" msg="访问资产"
```

### 审批日志

```text
dev_type="31" dev_ver="v3.262209.30523_SAG.1" time="2023-03-16 16:57:30" dev_name="NSAG" pri="6" dev_ip="10.8.214.103" log_type="110199" vsys_id="" vsys_name="default" name="运维审批" oper="add" account="admin" src_ip="10.53.81.110" oper_result="成功" msg="触发会话审批规则"
```

### 系统日志

```text
dev_type="31" dev_ver="v3.262209.30523_SAG.1" time="2023-03-16 17:49:29" dev_name="NSAG" pri="6" dev_ip="10.8.214.103" log_type="110199" vsys_id="" vsys_name="default" name="系统配置" oper="set" account="admin" src_ip="10.53.81.110" oper_result="成功" msg="编辑邮箱设置"
```

### 管理日志

```text
dev_type="31" dev_ver="v3.262209.30518_SAG.1" time="2023-01-31 18:09:48" dev_name="NSAG" pri="6" dev_ip="10.8.214.104" log_type="110199" vsys_id="" vsys_name="default" name="资产管理" oper="import" account="admin" src_ip="10.53.81.110" oper_result="成功" msg="导入资产"
```

### 告警日志

```text
dev_type="31" dev_ver="v3.262209.30523_SAG.1" time="2023-03-16 19:14:45" dev_name="NSAG" pri="5" dev_ip="10.8.214.103" log_type="110199" vsys_id="" vsys_name="default" name="审计管理" oper="add" account="admin" src_ip="" oper_result="成功" msg="触发告警：admin访问资产214.162"
```

## 必填内容

所有字段均为必填内容，具体描述如下：

| 英文字段名称 | 中文字段名称 | 字段描述和要求 | 数据类型 | 样例 |
| --- | --- | --- | --- | --- |
| time | 时间 | 日志产生时间，时间格式 `yyyy-MM-dd HH:mm:ss`，默认取本地时间 | 时间戳 | `2021-11-22 12:22:32` |
| name | 事件名称 | 模块类型 | 字符串 | `用户管理`、`资产管理` |
| dev_ip | 产品ip地址 | 设备或产品的 IPv4 和 IPv6 地址，默认 IPv4 地址 | 字符串 | `192.168.1.1` |
| dev_ver | 产品版本号 | 设备或者产品的版本号 | 字符串 | `v3.262209.30518_SAG.1` |
| dev_name | 产品名称 | 设备或者产品的名称，根据公司规范，本产品使用 `NSAG` | 字符串 | `NSAG` 代表堡垒机 |
| dev_type | 产品类型 | 产品类型 ID，根据规范，本产品使用 `31` | 整数 | `31` 代表堡垒机 |
| log_type | 日志类型 | 日志类型 | 字符串 | `100199` 状态监控、`100299` 升级日志、`100399` 运行日志、`110199` 系统操作、`110299` 授权日志、`110399` 认证日志、`110499` 主机日志 |
| pri | 日志级别 | 范围 `0-7`：紧急、警报、严重、错误、警告、信息、调试 | 整数 | `6` |
| vsys_id | 租户Id | 租户Id | 字符串 | `""` 目前没有值 |
| vsys_name | 租户名称 | 租户名称 | 字符串 | `default` |
| oper | 操作 | 描述某一个具体的操作，具体类型见操作类型表格 | 字符串 | `add` |
| account | 帐号 | 登录的帐号 | 字符串 | `admin`、`superman` |
| src_ip | 源IPv4地址 | 多个地址使用英文 `,` 分割 | 字符串 | `192.168.1.1` |
| oper_result | 操作结果 | 描述某一个操作的结果 | 字符串 | `成功`、`失败` |
| msg | 日志详情 | 描述具体的一个操作 | 字符串 | `新建局域网` |

## 操作类型

此表枚举了 `oper` 字段中内容的意义。

| 字段 | 描述 |
| --- | --- |
| add | 新建 |
| save | 保存 |
| update | 更新 |
| upgrade | 升级 |
| set | 编辑 |
| del | 删除 |
| export | 导出 |
| import | 导入 |
| start | 启用 |
| stop | 停用 |
| create | 创建 |
| download | 下载 |
| upload | 上传 |
| rollback | 回滚 |
| send | 发送 |
| play | 播放 |
| sync | 同步 |
| login | 登录 |
| logout | 登出 |
| revoke | 撤销 |
| publish | 发布 |
| carry_out | 执行 |
| clean | 清除 |
| reduction | 还原 |
| restart | 重启 |
| data_dumps | 转存 |
| shutdown | 关机 |
| replace | 替换 |
| monitor | 监控 |
| block | 阻断 |
| sso | 单点登录 |
| sso_end | 单点关闭 |
| extract | 抽取 |
| push | 推送 |
| connect_test | 连通性测试 |
| scan | 扫描 |
| empty | 清空 |
| connect | 连接 |
| deposit | 托管 |
| copy | 复制 |
| view | 查看 |
| collect | 收藏 |
| cancel_collect | 取消收藏 |
| lock | 锁定 |
| unlock | 解锁 |
| search | 搜索 |
| location | 定位 |
| reiterate | 重申 |
| refresh | 刷新 |
| backup | 备份 |
| debug | 调试 |
