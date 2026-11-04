# 奇安信堡垒机 Syslog 日志格式说明

来源文档：`1-doc/【堡垒机】【数据维护】syslog日志格式说明_KB47750-20251202.pdf`（知识编号 47750；文档声明适用于堡垒机 3.6.0.0；页脚修订标记 20251202）。
底层日志路径：`/var/log/systemlog`；字段以 `key=value` 逗号分隔。

## 拟生成日志类型清单

> 按 PDF「2 SYSLOG日志说明」下 **2.1～2.14** 独立章节生成（每种 `logType` 一类）。
> 与历史导入曾将 2.8/2.10/2.13 合并为 `bh_ops_audit_log` 不同：本版 org-desc 按源文档拆分为三类，便于后续映射确认。

| 章节 | 原表名 | 日志中文名 | logType | 日志类别（业务初判） |
| --- | --- | --- | --- | --- |
| 2.1 | `bh_system_login_log` | 堡垒机系统登录日志 | `YAB_SYSTEM_LOGIN_LOG` | 终端日志 |
| 2.2 | `bh_resource_login_log` | 堡垒机资源登录日志 | `YAB_RESOURCE_LOGIN_LOG` | 终端日志 |
| 2.3 | `bh_command_operation_log` | 堡垒机命令操作日志 | `YAB_CMD_OPS_LOG` | 终端日志 |
| 2.4 | `bh_file_operation_log` | 堡垒机文件操作日志 | `YAB_FILE_OPS_LOG` | 终端日志 |
| 2.5 | `bh_two_person_authorization_log` | 堡垒机双人授权日志 | `YAB_DBL_AUTH_LOG` | 终端日志 |
| 2.6 | `bh_his_session_record_log` | 堡垒机历史会话记录日志 | `YAB_HISTORY_SESSION_LOG` | 终端日志 |
| 2.7 | `bh_api_risk_log` | 堡垒机API风险日志 | `YAB_API_RISK_LOG` | 告警日志 |
| 2.8 | `bh_system_status_log` | 堡垒机系统状态日志 | `YAB_SYSTEM_STATUS_LOG` | 终端日志 |
| 2.9 | `bh_system_status_alert` | 堡垒机系统状态告警 | `YAB_SYSTEM_ALARM_LOG` | 告警日志 |
| 2.10 | `bh_system_operate_log` | 堡垒机系统操作日志 | `YAB_SYSTEM_OPERATE_LOG` | 终端日志 |
| 2.11 | `bh_session_share_log` | 堡垒机会话协同日志 | `YAB_SESSION_SHARE_LOG` | 终端日志 |
| 2.12 | `bh_host_risk_log` | 堡垒机主机风险日志 | `YAB_HOST_RISK_LOG` | 告警日志 |
| 2.13 | `bh_system_event_log` | 堡垒机操作系统日志 | `YAB_SYSTEM_EVENT_LOG` | 终端日志 |
| 2.14 | `bh_middleware_log` | 堡垒机中间件日志 | `YAB_MIDDLE_WARE_LOG` | 终端日志 |

## 公共字段说明

- 多数日志含设备公共字段：`prod_name` / `prod_id` / `prod_version` / `prod_ips`
- `prod_ips` 为多网卡 IP 数组文本
- 字段表列与 PDF 一致：`名称` / `类型` / `最大长度` / `是否可为空` / `说明`

## 2.1 系统登录日志

- 原表名 / log_type 标识：`bh_system_login_log`（syslog `logType=YAB_SYSTEM_LOGIN_LOG`）
- 日志中文名：堡垒机系统登录日志
- 文档章节：2.1 系统登录日志
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
logType=YAB_SYSTEM_LOGIN_LOG, time=2018-03-05 16:28:34, user=admin, sourceIP=192.xxx.xxx.20, operation=Logged in, logonType=Web, result=Success, prod_name=堡垒机, prod_id=f73b12355cd64a4ea36d42ed9c4d1e4e, prod_version=3.4.44.0, prod_ips=[10.xxx.xxx.127,192.xxx.xxx.55]
```

### 源字段定义

> 列与源 PDF 字段表一致。

| 名称 | 类型 | 最大长度 | 是否可为空 | 说明 |
| --- | --- | --- | --- | --- |
| logType | String | 20 | 否 | 日志类型，YAB_SYSTEM_LOGIN_LOG |
| time | String | 19 | 否 | 登录时间 |
| user | String | 64 | 否 | 用户名 |
| sourceIP | String | 12 | 否 | 来源 IP |
| operation | String | 9 | 否 | 操作,分别有Logged in(登入）、Logged out（登出） |
| logonType | String | 15 | 否 | 登录方式，分别有WEB页面、SSH客户端、FTP客户端、SFTP客户端、数据库客户端、SCP客户端、app登录、rdp 客户端 |
| result | String | 7 | 否 | 结果，分别为成功、失败 |
| prod_name | String | 16 | 否 | 堡垒机设备名称 |
| prod_id | String | 32 | 否 | 堡垒机设备ID（堡垒机产品ID） |
| prod_version | String | 16 | 否 | 堡垒机设备版本标识 |
| prod_ips | String | 512 | 否 | 堡垒机设备IP列表（堡垒机 ip，可能存在多网卡所以是一个数组） |

> 字段行数：11。

## 2.2 资源登录日志

- 原表名 / log_type 标识：`bh_resource_login_log`（syslog `logType=YAB_RESOURCE_LOGIN_LOG`）
- 日志中文名：堡垒机资源登录日志
- 文档章节：2.2 资源登录日志
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
logType=YAB_RESOURCE_LOGIN_LOG, startTime=2018-03-05 16:49:57, endTime=2018-03-05 16:49:57, user=admin, sourceIP=192.xxx.xxx.20, resource=主机 1, targetIP=192.xxx.xxx.40, protocol=SSH, account=root, prod_name=堡垒机, prod_id=f73b12355cd64a4ea36d42ed9c4d1e4e, prod_version=3.4.44.0, prod_ips=[10.xxx.xxx.127,192.xxx.xxx.55]
```

### 源字段定义

> 列与源 PDF 字段表一致。

| 名称 | 类型 | 最大长度 | 是否可为空 | 说明 |
| --- | --- | --- | --- | --- |
| logType | String | 22 | 否 | 日志类型，YAB_RESOURCE_LOGIN_LOG |
| startTime | String | 19 | 否 | 登录资源时间 |
| endTime | String | 19 | 否 | 退出登录时间 |
| user | String | 64 | 否 | 用户名 |
| sourceIP | String | 12 | 否 | 来源 IP |
| resource | String | 128 | 否 | 资源名称 |
| targetIP | String | 12 | 否 | 资源 IP |
| protocol | String | 17 | 否 | 资源协议类型，例如ssh、scp、sftp等 |
| account | String | 17 | 否 | 资源账户 |
| prod_name | String | 16 | 否 | 堡垒机设备名称 |
| prod_id | String | 32 | 否 | 设备ID（堡垒机产品id） |
| prod_version | String | 16 | 否 | 堡垒机设备版本标识 |
| prod_ips | String | 512 | 否 | 堡垒机设备IP列表（堡垒机 ip，可能存在多网卡所以是一个数组） |

> 字段行数：13。

## 2.3 命令操作日志

- 原表名 / log_type 标识：`bh_command_operation_log`（syslog `logType=YAB_CMD_OPS_LOG`）
- 日志中文名：堡垒机命令操作日志
- 文档章节：2.3 命令操作日志
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
logType=YAB_CMD_OPS_LOG, time=2018-03-05 17:56:15, user=admin, sourceIP=192.xxx.xxx.20, resource=主机1, targetIP=192.xxx.xxx.40, command=ls, action=disconnect, prod_name=堡垒机, prod_id=f73b12355cd64a4ea36d42ed9c4d1e4e, prod_version=3.4.44.0, prod_ips=[10.xxx.xxx.127,192.xxx.xxx.55]
```

### 源字段定义

> 列与源 PDF 字段表一致。

| 名称 | 类型 | 最大长度 | 是否可为空 | 说明 |
| --- | --- | --- | --- | --- |
| logType | String | 15 | 否 | 日志类型，YAB_CMD_OPS_LOG |
| time | String | 19 | 否 | 命令操作时间 |
| user | String | 64 | 否 | 用户名 |
| sourceIP | String | 12 | 否 | 来源 IP |
| resource | String | 128 | 否 | 资源名称 |
| targetIP | String | 12 | 否 | 资源 IP |
| command | String | 15000 | 否 | 操作命令 |
| action | String | 12 | 否 | 执行动作，包含：disconnect（断开连接），reject（拒绝执行），req-approval（动态授权），permit（默认允许执行） |
| prod_name | String | 16 | 否 | 堡垒机设备名称 |
| prod_id | String | 32 | 否 | 堡垒机设备ID（堡垒机产品id） |
| prod_version | String | 16 | 否 | 堡垒机设备版本标识 |
| prod_ips | String | 512 | 否 | 堡垒机设备IP列表（堡垒机 ip，可能存在多网卡所以是一个数组） |
| session_id | Integer | 2147483647 | 否 | 会话ID |
| protocol | String | 17 | 否 | 资源协议类型，例如ssh、scp、sftp等 |

> 字段行数：14。

## 2.4 文件操作日志

- 原表名 / log_type 标识：`bh_file_operation_log`（syslog `logType=YAB_FILE_OPS_LOG`）
- 日志中文名：堡垒机文件操作日志
- 文档章节：2.4 文件操作日志
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
logType=YAB_FILE_OPS_LOG, time=2018-03-05 17:56:15, user=admin, sourceIP=192.xxx.xxx.20, resource=主机1, targetIP=192.xxx.xxx.40, operation=Upload, filename=文件 1, sourcePath=, targetPath=, size=122.5KB, result=Success, prod_name=堡垒机, prod_id=f73b12355cd64a4ea36d42ed9c4d1e4e, prod_version=3.4.44.0, prod_ips=[10.xxx.xxx.127,192.xxx.xxx.55]
```

### 源字段定义

> 列与源 PDF 字段表一致。

| 名称 | 类型 | 最大长度 | 是否可为空 | 说明 |
| --- | --- | --- | --- | --- |
| logType | String | 16 | 否 | 日志类型类型，YAB_FILE_OPS_LOG |
| time | String | 19 | 否 | 传输文件时间 |
| user | String | 64 | 否 | 用户名 |
| sourceIP | String | 12 | 否 | 来源 IP |
| resource | String | 128 | 否 | 资源名称 |
| targetIP | String | 12 | 否 | 资源 IP |
| operation | String | 16 | 否 | 操作命令 |
| filename | String | 500 | 否 | 文件或文件夹名称 |
| sourcePath | String | 500 | 否 | 源路径 |
| targetPath | String | 500 | 否 | 目标路径 |
| size | String | 11 | 否 | 文件大小 |
| result | String | 7 | 否 | 结果，分别为Success、Failed |
| prod_name | String | 16 | 否 | 堡垒机设备名称 |
| prod_id | String | 32 | 否 | 堡垒机设备ID（堡垒机产品id） |
| prod_version | String | 16 | 否 | 堡垒机设备版本标识 |
| prod_ips | String | 512 | 否 | 堡垒机设备IP列表（堡垒机 ip，可能存在多网卡所以是一个数组） |

> 字段行数：16。

## 2.5 双人授权日志

- 原表名 / log_type 标识：`bh_two_person_authorization_log`（syslog `logType=YAB_DBL_AUTH_LOG`）
- 日志中文名：堡垒机双人授权日志
- 文档章节：2.5 双人授权日志
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
logType=YAB_DBL_AUTH_LOG, time=2018-03-05 16:49:57, user=abc, sourceIP=192.xxx.xxx.20, resource=主机 1, targetIP=192.xxx.xxx.40, approver=admin, prod_name=堡垒机, prod_id=f73b12355cd64a4ea36d42ed9c4d1e4e, prod_version=3.4.44.0, prod_ips=[10.xxx.xxx.127,192.xxx.xxx.55]
```

### 源字段定义

> 列与源 PDF 字段表一致。

| 名称 | 类型 | 最大长度 | 是否可为空 | 说明 |
| --- | --- | --- | --- | --- |
| logType | String | 16 | 否 | 日志类型，YAB_DBL_AUTH_LOG |
| time | String | 19 | 否 | 传输文件时间 |
| user | String | 64 | 否 | 被授权人用户名 |
| sourceIP | String | 12 | 否 | 来源 IP |
| resource | String | 128 | 否 | 资源名称 |
| targetIP | String | 12 | 否 | 资源 IP |
| approver | String | 64 | 否 | 授权人用户名 |
| prod_name | String | 16 | 否 | 堡垒机设备名称 |
| prod_id | String | 32 | 否 | 堡垒机设备ID（堡垒机产品id） |
| prod_version | String | 16 | 否 | 堡垒机设备版本标识 |
| prod_ips | String | 512 | 否 | 堡垒机设备IP列表（堡垒机 ip，可能存在多网卡所以是一个数组） |

> 字段行数：11。

## 2.6 历史会话日志

- 原表名 / log_type 标识：`bh_his_session_record_log`（syslog `logType=YAB_HISTORY_SESSION_LOG`）
- 日志中文名：堡垒机历史会话记录日志
- 文档章节：2.6 历史会话日志
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
logType=YAB_HISTORY_SESSION_LOG, startTime=2024-03-06 10:39:04, endTime=2024-03-06 10:40:45, user=admin<admin>, sourceIP=10.xxx.xxx.30, resource=DefaultRegion_Linux_10.xxx.xxx.78_22, targetIP=10.xxx.xxx.78, protocol=SSH, account=root, historySession=http://10.xxx.xxx.78:80/shareRecord.html?id=3MjBUfQ12URbyJgY7Lul2gp6P2MMOYL+8p1HmA==, prod_name=堡垒机, prod_id=a4a1a7d27403424eae9fda6c6747c625, prod_version=V3.4.44.0, prod_ips=[10.xxx.xxx.78,10.xxx.xxx.90]
```

### 源字段定义

> 列与源 PDF 字段表一致。

| 名称 | 类型 | 最大长度 | 是否可为空 | 说明 |
| --- | --- | --- | --- | --- |
| logType | String | 20 | 否 | 日志类型，YAB_HISTORY_SESSION_LOG |
| startTime | String | 19 | 否 | 会话开始时间 |
| endTime | String | 19 | 否 | 会话结束时间 |
| user | String | 64 | 否 | 用户名 |
| sourceIP | String | 12 | 否 | 来源 IP |
| resource | String | 200 | 否 | 运维资源名称 |
| targetIP | String | 12 | 否 | 运维资源IP |
| protocol | String | 20 | 否 | 运维协议 |
| account | String | 64 | 否 | 运维账户 |
| historySession | String | 200 | 否 | 会话播放地址 |
| prod_name | String | 16 | 否 | 设备名称 |
| prod_id | String | 32 | 否 | 堡垒机设备ID（堡垒机产品id） |
| prod_version | String | 16 | 否 | 堡垒机设备版本标识 |
| prod_ips | String | 512 | 否 | 堡垒机设备IP列表（堡垒机 ip，可能存在多网卡所以是一个数组） |

> 字段行数：14。

## 2.7 API风险日志

- 原表名 / log_type 标识：`bh_api_risk_log`（syslog `logType=YAB_API_RISK_LOG`）
- 日志中文名：堡垒机API风险日志
- 文档章节：2.7 API风险日志
- 日志类别（业务初判）：告警日志
- 说明：源字段名 `souceIp` 为文档原始拼写（非 sourceIp）。

### 原始日志样例

```text
logType=YAB_API_RISK_LOG, time=2022-11-29 22:00:10, souceIp=192.xxx.xxx.20, user=admin, prod_name=堡垒机, prod_id=f73b12355cd64a4ea36d42ed9c4d1e4e, prod_version=3.4.44.0, prod_ips=[10.xxx.xxx.127,192.xxx.xxx.55], ipStatus=封停, accessApi=/3.0/authService/config, result=已拦截, content=登录系统后台，密码错误
```

### 源字段定义

> 列与源 PDF 字段表一致。

| 名称 | 类型 | 最大长度 | 是否可为空 | 说明 |
| --- | --- | --- | --- | --- |
| logType | String | 20 | 否 | 日志类型，YAB_API_RISK_LOG |
| time | string | 19 | 否 | 日志产生时间 |
| souceIp | string | 100 | 否 | 源 IP |
| user | string | 100 | 否 | 登录用户名 |
| prod_name | String | 16 | 否 | 堡垒机设备名称 |
| prod_id | String | 32 | 否 | 堡垒机设备ID（堡垒机产品id） |
| prod_version | String | 16 | 否 | 堡垒机设备版本标识 |
| prod_ips | String | 512 | 否 | 堡垒机设备IP列表（堡垒机 ip，可能存在多网卡所以是一个数组） |
| ipStatus | string | 10 | 否 | IP 状态 |
| accessApi | string | 1024 | 否 | 访问的API 名称 |
| result | string | 128 | 否 | 攻击结果 |
| content | string | 1024 | 否 | 日志内容 |

> 字段行数：12。

## 2.8 系统状态日志

- 原表名 / log_type 标识：`bh_system_status_log`（syslog `logType=YAB_SYSTEM_STATUS_LOG`）
- 日志中文名：堡垒机系统状态日志
- 文档章节：2.8 系统状态日志
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
logType=YAB_SYSTEM_STATUS_LOG, prod_name=堡垒机, prod_id=f73b12355cd64a4ea36d42ed9c4d1e4e, prod_version=3.4.44.0, prod_ips=[10.xxx.xxx.127,192.xxx.xxx.55], time=2022-11-29 22:00:10, cpu=5.06, mem=61.84, read=56681500, write=940099000
```

### 源字段定义

> 列与源 PDF 字段表一致。

| 名称 | 类型 | 最大长度 | 是否可为空 | 说明 |
| --- | --- | --- | --- | --- |
| logType | String | 20 | 否 | 日志类型，YAB_SYSTEM_STATUS_LOG |
| prod_name | String | 16 | 否 | 堡垒机设备名称 |
| prod_id | String | 32 | 否 | 堡垒机设备ID（堡垒机产品ID） |
| prod_version | String | 16 | 否 | 堡垒机设备版本标识 |
| prod_ips | String | 512 | 否 | 堡垒机设备IP列表（堡垒机 ip，可能存在多网卡所以是一个数组） |
| time | string | 19 | 否 | 日志产生时间 |
| cpu | float | / | 否 | cpu使用率% |
| mem | float | / | 否 | 内存使用率% |
| read | float | / | 否 | 磁盘读速 MBytes/s |
| write | float | / | 否 | 磁盘写速 MBytes/s |

> 字段行数：10。

## 2.9 系统告警日志

- 原表名 / log_type 标识：`bh_system_status_alert`（syslog `logType=YAB_SYSTEM_ALARM_LOG`）
- 日志中文名：堡垒机系统状态告警
- 文档章节：2.9 系统告警日志
- 日志类别（业务初判）：告警日志
- 说明：源表类型列对 time 写作 `sting`（文档原文）。

### 原始日志样例

```text
logType=YAB_SYSTEM_ALARM_LOG, prod_name=堡垒机, prod_id=f73b12355cd64a4ea36d42ed9c4d1e4e, prod_version=3.4.44.0, prod_ips=[10.xxx.xxx.127,192.xxx.xxx.55], time=2022-06-30 17:38:35, user=admin, alarmModule=系统性能, systemHardType=CPU, threshold=50, msgType=系统消息, alarmLevel=低, alarmMsg=CPU使用率超过50%
```

### 源字段定义

> 列与源 PDF 字段表一致。

| 名称 | 类型 | 最大长度 | 是否可为空 | 说明 |
| --- | --- | --- | --- | --- |
| logType | String | 20 | 否 | 日志类型，YAB_SYSTEM_ALARM_LOG |
| prod_name | String | 16 | 否 | 堡垒机设备名称 |
| prod_id | String | 32 | 否 | 堡垒机设备ID（堡垒机产品ID） |
| prod_version | String | 16 | 否 | 设备版本标识 |
| prod_ips | String | 512 | 否 | 堡垒机设备IP列表（堡垒机 ip，可能存在多网卡所以是一个数组） |
| time | sting | 19 | 否 | 日志产生时间 |
| user | string | 16 | 否 | 告警触发用户名 |
| alarmModule | string | 10 | 否 | 告警模块（此次只需记录“系统性能”模块） |
| systemHardType | string | 10 | 否 | 触发告警硬件类型，系统性能时必填，分别为CPU、内存、磁盘 |
| threshold | int | 10 | 否 | 告警阈值 |
| msgType | string | 10 | 否 | 消息类型 |
| alarmLevel | string | 5 | 否 | 告警等级 |
| alarmMsg | string | 1024 | 否 | 告警消息 |

> 字段行数：13。

## 2.10 系统操作日志

- 原表名 / log_type 标识：`bh_system_operate_log`（syslog `logType=YAB_SYSTEM_OPERATE_LOG`）
- 日志中文名：堡垒机系统操作日志
- 文档章节：2.10 系统操作日志
- 日志类别（业务初判）：终端日志
- 说明：样例键名为 `sourceIP`，字段表写为 `sourceIp`；以字段表为准，样例保留文档原文。

### 原始日志样例

```text
logType=YAB_SYSTEM_OPERATE_LOG, prod_name=堡垒机, prod_id=f73b12355cd64a4ea36d42ed9c4d1e4e, prod_version=3.4.44.0, prod_ips=[10.xxx.xxx.127,192.xxx.xxx.55], time=2018-03-05 16:28:34, user=admin, operateModule=系统, sourceIP=192.xxx.xxx.20, operationMsg=更新授权, result=Success
```

### 源字段定义

> 列与源 PDF 字段表一致。

| 名称 | 类型 | 最大长度 | 是否可为空 | 说明 |
| --- | --- | --- | --- | --- |
| logType | String | 20 | 否 | 日志类型，YAB_SYSTEM_OPERATE_LOG |
| prod_name | String | 16 | 否 | 堡垒机设备名称 |
| prod_id | String | 32 | 否 | 堡垒机设备ID（堡垒机产品ID） |
| prod_version | String | 16 | 否 | 堡垒机设备版本标识 |
| prod_ips | String | 512 | 否 | 堡垒机设备IP列表（堡垒机 ip，可能存在多网卡所以是一个数组） |
| time | string | 19 | 否 | 日志产生时间 |
| user | string | 16 | 否 | 日志产生来源用户 |
| sourceIp | string | 100 | 否 | 日志产生来源ip |
| operateModule | string | 10 | 否 | 日志模块 |
| operationMsg | string | 1024 | 否 | 日志内容信息 |
| result | string | 10 | 否 | 日志生成结果 |

> 字段行数：11。

## 2.11 会话协同日志

- 原表名 / log_type 标识：`bh_session_share_log`（syslog `logType=YAB_SESSION_SHARE_LOG`）
- 日志中文名：堡垒机会话协同日志
- 文档章节：2.11 会话协同日志
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
logType=YAB_SESSION_SHARE_LOG, shareUser=admin, user=testUser, prod_name=堡垒机, prod_id=f73b12355cd64a4ea36d42ed9c4d1e4e, prod_version=3.4.44.0, prod_ips=[10.xxx.xxx.127,192.xxx.xxx.55], joinTime=2022-12-01 10:59:08, exitTime=2022-12-01 11:01:45, sourceIp=192.xxx.xxx.20
```

### 源字段定义

> 列与源 PDF 字段表一致。

| 名称 | 类型 | 最大长度 | 是否可为空 | 说明 |
| --- | --- | --- | --- | --- |
| logType | String | 18 | 否 | 日志类型，YAB_SESSION_SHARE_LOG |
| shareUser | String | 16 | 否 | 会话发起用户 |
| user | string | 16 | 否 | 会话协同用户 |
| prod_name | String | 16 | 否 | 堡垒机设备名称 |
| prod_id | String | 32 | 否 | 堡垒机设备ID（堡垒机产品 ID） |
| prod_version | String | 16 | 否 | 堡垒机设备版本标识 |
| prod_ips | String | 512 | 否 | 堡垒机设备IP列表（堡垒机 ip，可能存在多网卡所以是一个数组） |
| joinTime | string | 19 | 否 | 协同会话加入时间 |
| exitTime | string | 19 | 否 | 协同会话退出时间 |
| sourceIp | string | 100 | 否 | 协同会话来源ip |

> 字段行数：10。

## 2.12 主机风险日志

- 原表名 / log_type 标识：`bh_host_risk_log`（syslog `logType=YAB_HOST_RISK_LOG`）
- 日志中文名：堡垒机主机风险日志
- 文档章节：2.12 主机风险日志
- 日志类别（业务初判）：告警日志
- 说明：文档枚举写作 `PRODCESS`（原文如此）。

### 原始日志样例

```text
logType=YAB_HOST_RISK_LOG, time=2022-11-24 17:29:43, user=root, prod_name=堡垒机, prod_id=f73b12355cd64a4ea36d42ed9c4d1e4e, prod_version=3.4.44.0, prod_ips=[10.xxx.xxx.127,192.xxx.xxx.55], riskType=risk_user, content=system risk account:yabroot
```

### 源字段定义

> 列与源 PDF 字段表一致。

| 名称 | 类型 | 最大长度 | 是否可为空 | 说明 |
| --- | --- | --- | --- | --- |
| logType | String | 18 | 否 | 日志类型，YAB_HOST_RISK_LOG |
| time | String | 19 | 否 | 日志产生时间 |
| user | String | 16 | 否 | 系统用户名 |
| prod_name | String | 16 | 否 | 堡垒机设备名称 |
| prod_id | String | 32 | 否 | 堡垒机设备ID（堡垒机产品ID） |
| prod_version | String | 16 | 否 | 堡垒机设备版本标识 |
| prod_ips | String | 512 | 否 | 堡垒机设备IP列表（堡垒机 ip，可能存在多网卡所以是一个数组） |
| riskType | String | 16 | 否 | 风险类型，分别为USER（风险用户）、PRODCESS（风险进程）、NET_CONNECT（风险网络连接） |
| content | String | 15000 | 否 | 风险内容 |

> 字段行数：9。

## 2.13 操作系统日志

- 原表名 / log_type 标识：`bh_system_event_log`（syslog `logType=YAB_SYSTEM_EVENT_LOG`）
- 日志中文名：堡垒机操作系统日志
- 文档章节：2.13 操作系统日志
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
logType=YAB_SYSTEM_EVENT_LOG, time=2022-11-24 17:29:43, user=root, prod_name=堡垒机, prod_id=f73b12355cd64a4ea36d42ed9c4d1e4e, prod_version=3.4.44.0, prod_ips=[10.xxx.xxx.127,192.xxx.xxx.55], eventType=sshd, content=session opened for user sysuser by (uid=0)
```

### 源字段定义

> 列与源 PDF 字段表一致。

| 名称 | 类型 | 最大长度 | 是否可为空 | 说明 |
| --- | --- | --- | --- | --- |
| logType | String | 20 | 否 | 日志类型，YAB_SYSTEM_EVENT_LOG |
| time | String | 19 | 否 | 日志产生时间 |
| user | String | 16 | 否 | 系统用户名 |
| prod_name | String | 16 | 否 | 堡垒机设备名称 |
| prod_id | String | 32 | 否 | 堡垒机设备ID（堡垒机产品ID） |
| prod_version | String | 16 | 否 | 堡垒机设备版本标识 |
| prod_ips | String | 512 | 否 | 堡垒机设备IP列表（堡垒机 ip，可能存在多网卡所以是一个数组） |
| eventType | String | 16 | 否 | 事件类型 |
| content | String | 15000 | 否 | 事件内容 |

> 字段行数：9。

## 2.14 中间件日志

- 原表名 / log_type 标识：`bh_middleware_log`（syslog `logType=YAB_MIDDLE_WARE_LOG`）
- 日志中文名：堡垒机中间件日志
- 文档章节：2.14 中间件日志
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
logType=YAB_MIDDLE_WARE_LOG, time=2022-11-24 17:29:43, user=root, prod_name=堡垒机, prod_id=f73b12355cd64a4ea36d42ed9c4d1e4e, prod_version=3.4.44.0, prod_ips=[10.xxx.xxx.127,192.xxx.xxx.55], middleType=redis, content=start redis service
```

### 源字段定义

> 列与源 PDF 字段表一致。

| 名称 | 类型 | 最大长度 | 是否可为空 | 说明 |
| --- | --- | --- | --- | --- |
| logType | String | 20 | 否 | 日志类型，YAB_MIDDLE_WARE_LOG |
| time | String | 19 | 否 | 日志产生时间 |
| user | String | 16 | 否 | 系统用户名 |
| prod_name | String | 16 | 否 | 堡垒机设备名称 |
| prod_id | String | 32 | 否 | 堡垒机设备ID（堡垒机产品ID） |
| prod_version | String | 16 | 否 | 堡垒机设备版本标识 |
| prod_ips | String | 512 | 否 | 堡垒机设备IP列表（堡垒机 ip，可能存在多网卡所以是一个数组） |
| middleType | String | 16 | 否 | 中间件类型 |
| content | String | 15000 | 否 | 操作内容 |

> 字段行数：9。

## 源提取说明

- 主源为 PDF 原生表格（`pdfplumber.find_tables`）；页脚水印 `liliangwei-20251202` 已清洗。
- 个别单元格被水印污染（如 `account`/`endTime` 字段名），已按同页上下文与样例键名回填。
- 样例已去掉跨页标记，并合并 PDF 折行；中文词内异常空格按 CJK 折行规则尽量还原。
- `origin-mapping.csv` 中另有账号锁定/黑名单/配置审计等表，**不在本 PDF syslog 章节内**，未列入本版清单。

