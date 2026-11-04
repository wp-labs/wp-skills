# 北信源网络接入控制系统（准入网关）SYSLOG 日志说明
来源文档：`1-doc/网络接入控制系统SYSLOG接口说明文档V1.1.docx`（北京北信源软件股份有限公司）。
说明：文档描述准入网关与平台 SYSLOG 对接的事件/日志接口定义。

字段表列与源 DOCX 一致：`字段名` / `类型` / `描述`（源表无独立示例列；示例见各节原始日志样例）。

## 拟生成日志类型清单
| 原表名 | 日志中文名 | 文档章节 | 日志类别 |
| --- | --- | --- | --- |
| `device_event` | 设备事件 | 设备事件 | 告警日志 |
| `terminal_event` | 终端事件 | 终端事件 | 告警日志 |
| `user_event` | 用户事件 | 用户事件 | 告警日志 |
| `guest_event` | 访客事件 | 访客事件 | 告警日志 |
| `network_event` | 网络事件 | 网络事件 | 告警日志 |
| `system_event` | 系统事件 | 系统事件 | 终端日志 |
| `admin_op_log` | 管理员操作日志 | 管理员操作日志 | 终端日志 |
| `control_log` | 管控日志 | 管控日志 | 告警日志 |

## 事件列表（全局）

适用于设备/终端/用户/访客/网络/系统等事件类日志的 `event_id` / 事件名对照。

| 事件分类 | 事件名 | 事件ID |
| --- | --- | --- |
| 设备事件(0x0100) | 交换机端口UP | 0x0101 |
|  | 交换机端口DOWN | 0x0102 |
|  | 交换机端口切换到隔离VLAN | 0x0103 |
|  | 端口切换到正常VLAN | 0x0104 |
|  | 终端在交换机端口上认证失败 | 0x0105 |
|  | 用户在交换机端口上认证失败 | 0x0106 |
|  | 交换机端口MAC地址改变 | 0x0107 |
|  | 交换机端口疑似接入HUB设备 | 0x0108 |
|  | 终端伪装 | 0x0109 |
|  | 终端接入 | 0x010a |
|  | 终端离线 | 0x010b |
|  | 流量告警 | 0x010c |
|  | 发现交换机 | 0x010d |
|  | 交换机端口接入WAP设备 | 0x010e |
|  | 端口控制 | 0x010f |
|  | 设备接入 | 0x0110 |
|  | 端口认证 | 0x0111 |
|  | 端口状态 | 0x0112 |
| 终端事件(0x0200) | 终端注册成功 | 0x0201 |
|  | 终端卸载成功 | 0x0202 |
|  | 终端升级成功 | 0x0203 |
|  | 终端升级失败 | 0x0204 |
|  | 终端心跳超时 | 0x0205 |
|  | 终端心跳恢复 | 0x0206 |
|  | 终端被阻断 | 0x0207 |
|  | 终端被隔离 | 0x0208 |
|  | 终端IP地址改变 | 0x0209 |
|  | 终端MAC地址改变 | 0x020a |
|  | 终端SID冲突 | 0x020b |
|  | 终端状态改变 | 0x020c |
|  | 终端安检成功 | 0x020d |
|  | 终端安检失败 | 0x020e |
|  | 终端请求注册入网 | 0x020f |
|  | 终端审核通过 | 0x0210 |
|  | 终端审核不通过 | 0x0211 |
|  | 终端IP/MAC绑定与规定不符 | 0x0212 |
|  | 终端变更 | 0x0213 |
|  | 终端上线 | 0x0214 |
|  | 终端离线 | 0x0215 |
|  | 终端入网 | 0x0216 |
|  | 终端离网 | 0x0217 |
|  | 终端审核告警 | 0x0218 |
|  | 终端注册信息变更 | 0x0219 |
|  | 终端越权访问 | 0x021a |
|  | 终端伪装 | 0x021b |
| 用户事件(0x0300) | 用户认证成功 | 0x0301 |
|  | 用户认证失败 | 0x0302 |
|  | 用户强制登出 | 0x0303 |
|  | 用户超时登出 | 0x0304 |
|  | 用户手动注销 | 0x0305 |
| 访客事件(0x0400) | 访客信息审核成功 | 0x0401 |
|  | 访客信息审核失败 | 0x0402 |
|  | 访客认证成功 | 0x0403 |
|  | 访客认证失败 | 0x0404 |
|  | 访客强制登出 | 0x0405 |
|  | 访客超时登出 | 0x0406 |
|  | 访客申请成功 | 0x0407 |
|  | 访客申请失败 | 0x0408 |
| 网络事件(0x0500) | 发现网中网 | 0x0501 |
|  | 发现HUB设备 | 0x0502 |
|  | 发现双网互联 | 0x0503 |
|  | IP地址回收 | 0x0504 |
|  | IP地址未分配被使用 | 0x0505 |
|  | IP地址首次使用 | 0x0506 |
|  | IP地址上线 | 0x0507 |
|  | IP地址下线 | 0x0508 |
|  | 扫描行为发现 | 0x0509 |
|  | 网关域名解析 | 0x050a |
|  | IP地址冲突 | 0x050b |
|  | IP地址状态 | 0x050c |
|  | 探针连接失败 | 0x050d |
| 系统事件(0x0600) | 版本升级 | 0x0601 |
|  | 补丁升级 | 0x0602 |
|  | 设备重启 | 0x0603 |
|  | 升级License成功 | 0x0604 |
|  | 管理员登录成功 | 0x0605 |
|  | 管理员登录失败 | 0x0606 |
|  | 管理员超时 | 0x0607 |
|  | 设备处于master服务状态 | 0x0608 |
|  | 设备从备机切换为主机 | 0x0609 |
|  | 设备从主机切换为备机 | 0x060a |
|  | 服务异常 | 0x060b |
|  | 网口异常 | 0x060c |
|  | 硬件异常 | 0x060d |
|  | 系统异常 | 0x060e |
|  | 日志占用磁盘比例 | 0x060f |
|  | 设备关机 | 0x0610 |

## 设备事件

- 原表名 / log_type 标识：`device_event`
- 日志中文名：设备事件
- 文档章节：设备事件
- 产品：北信源准入网关 / 网络接入控制系统
- 日志类别（业务初判）：告警日志
- 日志格式模板：`devid=”%s” time=%d event_class_id=%d event_id=%d name=”%s” ipaddr=”%s” port_name=”%s” alarm=%d level=%d details=”%s”`

### 原始日志样例

```text
devid=”7bb0851bcb4cdfec3a5fcc662bdbad5e” time=1448961587 event_class_id=0x0100 event_id=0x0f01 name=”思科交换机” ipaddr=”10.1.100.2” port_name= ”FastEthernet1/0/9” alarm=1 level=5 details =”交换机[10.1.100.2]的端口[FastEthernet1/0/9]发生DOWN操作”
```

### 源字段定义

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | %s | 设备ID，值为32字节长度 |
| time | %d | 日志产生时间戳，单位秒 |
| event_class_id | %d | 0x0100:设备事件 |
| event_id | %d | 0x0100-0x01ff。 |
| name | %s | 设备名。 |
| ipaddr | %s | 终端IP地址，四段点分式，比如10.1.100.2 |
| port_name | %s | 端口名，比如FastEthernet1/0/9 |
| alarm | %d | 标识是否是告警事件。0：不是告警事件。1：是告警事件。 |
| level | %d | 告警级别。1：较低2：一般3：重要4：严重5：紧急 |
| details | %s | 事件信息,编码为UTF8。 |

> 字段行数：10（按 DOCX 原生表格抽取；表头与源文件一致）。

## 终端事件

- 原表名 / log_type 标识：`terminal_event`
- 日志中文名：终端事件
- 文档章节：终端事件
- 产品：北信源准入网关 / 网络接入控制系统
- 日志类别（业务初判）：告警日志
- 日志格式模板：`devid=”%s” time =%d event_class_id=%d event_id=%d name=”%s” ipaddr=”%s” macaddr=”%s” alarm=%d level=%d details=”%s”`

### 原始日志样例

```text
devid=”7bb0851bcb4cdfec3a5fcc662bdbad5e” time=1448961587 event_class_id=0x0200 event_id=0x0201 name=”LI-PC” ipaddr=”10.1.100.2” macaddr=”E0:50:8B:3D:BC:5B” alarm=1 level=5 details =”终端[10.1.100.2- E0:50:8B:3D:BC:5B]注册成功”
```

### 源字段定义

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | %s | 设备ID，值为32字节长度 |
| time | %d | 日志产生时间戳，单位秒 |
| event_class_id | %d | 0x0200:设备事件 |
| event_id | %d | 0x0200-0x02ff。 |
| name | %s | 设备名。 |
| ipaddr | %s | 终端IP地址，四段点分式，比如10.1.100.2 |
| macaddr | %s | 终端MAC地址，比如E0:50:8B:3D:BC:5B |
| alarm | %d | 标识是否是告警事件。0：不是告警事件。1：是告警事件。 |
| level | %d | 告警级别。1：较低2：一般3：重要4：严重5：紧急 |
| details | %s | 事件信息,编码为UTF8。 |

> 字段行数：10（按 DOCX 原生表格抽取；表头与源文件一致）。

## 用户事件

- 原表名 / log_type 标识：`user_event`
- 日志中文名：用户事件
- 文档章节：用户事件
- 产品：北信源准入网关 / 网络接入控制系统
- 日志类别（业务初判）：告警日志
- 日志格式模板：`devid=”%s” time=%d event_class_id=%d event_id=%d auth_name=”%s” authtype=”%s ”ipaddr=”%s” alarm=%d level=%d details=”%s”`

### 原始日志样例

```text
devid=”7bb0851bcb4cdfec3a5fcc662bdbad5e” time=1448961587 event_class_id=0x0300 event_id=0x0301 auth_name=”test”, authtype=”本地认证” ipaddr =”10.1.100.2” alarm=1 level=5 details =”用户[test]认证成功”
```

### 源字段定义

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | %s | 设备ID，值为32字节长度 |
| time | %s | 日志产生时间戳，单位秒 |
| event_class_id | %d | 0x0300:设备事件 |
| event_id | %d | 0x0300-0x03ff。 |
| auth_name | %s | 用户名。 |
| authtype | %s | 认证类型。 |
| ipaddr | %s | 用户登录设备，四段点分式，比如10.1.100.2 |
| alarm | %d | 标识是否是告警事件。0：不是告警事件。1：是告警事件。 |
| level | %d | 告警级别。1：较低2：一般3：重要4：严重5：紧急 |
| details | %s | 事件信息,编码为UTF8。 |

> 字段行数：10（按 DOCX 原生表格抽取；表头与源文件一致）。

## 访客事件

- 原表名 / log_type 标识：`guest_event`
- 日志中文名：访客事件
- 文档章节：访客事件
- 产品：北信源准入网关 / 网络接入控制系统
- 日志类别（业务初判）：告警日志
- 日志格式模板：`devid=”%s” time=%d event_class_id=%d event_id=%d auth_name=”%s” ipaddr=”%s” alarm=%d level=%d details=”%s”`

### 原始日志样例

```text
devid=”7bb0851bcb4cdfec3a5fcc662bdbad5e” time=1448961587 event_class_id=0x0400 event_id=0x0401 auth_name=”test”, ipaddr=”10.1.100.2” alarm=1 level=5 details =”访客[test]入网审核通过”
```

### 源字段定义

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | %s | 设备ID，值为32字节长度 |
| time | %d | 日志产生时间戳，单位秒 |
| event_class_id | %d | 0x0400:设备事件 |
| event_id | %s | 0x0400-0x04ff。 |
| auth_name | %s | 用户名。 |
| ipaddr | %s | 访客登录设备，四段点分式，比如10.1.100.2 |
| alarm | %d | 标识是否是告警事件。0：不是告警事件。1：是告警事件。 |
| level | %d | 告警级别。1：较低2：一般3：重要4：严重5：紧急 |
| details | %s | 事件信息,编码为UTF8。 |

> 字段行数：9（按 DOCX 原生表格抽取；表头与源文件一致）。

## 网络事件

- 原表名 / log_type 标识：`network_event`
- 日志中文名：网络事件
- 文档章节：网络事件
- 产品：北信源准入网关 / 网络接入控制系统
- 日志类别（业务初判）：告警日志
- 日志格式模板：`devid=”%s” time=%d event_class_id=%d event_id=%d name=”%s” ipaddr=”%s ”macaddr=”%s” alarm=%d level=%d details=”%s”`

### 原始日志样例

```text
devid=”7bb0851bcb4cdfec3a5fcc662bdbad5e” time=1448961587 event_class_id=0x0100 event_id=0x0f01 name=”NAT设备”ip=”10.1.100.2” macaddr=”E0:50:8B:3D:BC:5B” alarm=1 level=5 details =”发现NAT设备[10.1.100.2] ”
```

### 源字段定义

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | %s | 设备ID，值为32字节长度 |
| time | %d | 日志产生时间戳，单位秒 |
| event_class_id | %d | 0x0500:设备事件 |
| event_id | %s | 0x0500-0x05ff。 |
| name | %s | 设备名。 |
| ipaddr | %s | 终端IP地址，四段点分式，比如10.1.100.2 |
| macaddr | %s | 终端MAC地址，比如E0:50:8B:3D:BC:5B |
| alarm | %d | 标识是否是告警事件。0：不是告警事件。1：是告警事件。 |
| level | %d | 告警级别。1：较低2：一般3：重要4：严重5：紧急 |
| details | %s | 事件信息,编码为UTF8。 |

> 字段行数：10（按 DOCX 原生表格抽取；表头与源文件一致）。

## 系统事件

- 原表名 / log_type 标识：`system_event`
- 日志中文名：系统事件
- 文档章节：系统事件
- 产品：北信源准入网关 / 网络接入控制系统
- 日志类别（业务初判）：终端日志
- 日志格式模板：`devid=”%s” time=%d event_class_id=%d event_id=%d  alarm=%d level=%d details=”%s”`

### 原始日志样例

```text
devid=”7bb0851bcb4cdfec3a5fcc662bdbad5e” time=1448961587 event_class_id=0x0600 event_id=0x0601 alarm=1 level=5 details =”系统升级版本[v4.2.22A]成功”
```

### 源字段定义

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | %s | 设备ID，值为32字节长度 |
| time | %d | 日志产生时间戳，单位秒 |
| event_class_id | %d | 0x0600:设备事件 |
| event_id | %s | 0x0600-0x06ff。 |
| alarm | %d | 标识是否是告警事件。0：不是告警事件。1：是告警事件。 |
| level | %d | 告警级别。1：较低2：一般3：重要4：严重5：紧急 |
| details | %s | 事件信息,编码为UTF8。 |

> 字段行数：7（按 DOCX 原生表格抽取；表头与源文件一致）。

## 管理员操作日志

- 原表名 / log_type 标识：`admin_op_log`
- 日志中文名：管理员操作日志
- 文档章节：管理员操作日志
- 产品：北信源准入网关 / 网络接入控制系统
- 日志类别（业务初判）：终端日志
- 日志格式模板：`log_id=syslog devip=%s timestamp=%d user=%s ip=%s type=%s action=%s result=%s msg="%s"`

### 原始日志样例

```text
log_id=syslog devip=192.168.134.174 timestamp=1623231400 user=admin ip=192.168.134.179 type=日志配置 action=2 result=1 msg="log_id[syslog] 日志分类[系统日志] report_id[2] 上报服务[就是两个]"
```

### 源字段定义

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| event_id | %s | 操作日志标识：8192 |
| devip | %s | 网关IP |
| timestamp | %d | 日志产生时间戳，单位秒 |
| user | %s | 操作用户 |
| ip | %s | 操作终端IP地址 |
| type | %s | 操作菜单[管理员登录、例外设备管理...] |
| action | %s | 操作类型：1添加，2修改，3删除，4设置，5导入，6导出 |
| result | %s | 操作结果，0失败，1成功 |
| msg | %s | 操作详情 |

> 字段行数：9（按 DOCX 原生表格抽取；表头与源文件一致）。

## 管控日志

- 原表名 / log_type 标识：`control_log`
- 日志中文名：管控日志
- 文档章节：管控日志
- 产品：北信源准入网关 / 网络接入控制系统
- 日志类别（业务初判）：告警日志
- 日志格式模板：`log_id=syslog devid=%s time=%u class=%s event=%s ip=%s details=%s`

### 原始日志样例

```text
devid=9c0727282d3ec99e5fbb19c1a40fd60e time=1650356119 class=管控日志 event=阻断 ip=192.168.12.45 details="终端[192.168.12.45]命中黑名单被阻断"
```

### 源字段定义

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | %s | 探针ID，值为32字节长度 |
| time | %u | 日志产生时间戳，单位秒 |
| class | %s | 日志类型（管控日志） |
| event | %s | 阻断/放行 |
| ip | %s | 管控IP地址，四段点分式，比如10.1.100.2 |
| detail | %s | 详情 |

> 字段行数：6（按 DOCX 原生表格抽取；表头与源文件一致）。
