# 天融信防火墙原始日志说明

来源文档：`1-doc/防火墙日志规范v23.2.pdf`（天融信防火墙日志规范 V3.2294.23041_NGFW）。
传输：Syslog / WELF；格式：`key="value"` 键值对，字段间以空格分隔，value 使用双引号。

## 拟生成日志类型清单

| 原表名 | 日志中文名 | 文档章节 | index | recorder | 日志类别 |
| --- | --- | --- | --- | --- | --- |
| `topas_firewall_admin` | 管理员登陆日志 | 6.2.1 管理员登陆 | 2010 | admin | 终端日志 |
| `topas_firewall_ac` | 访问控制日志 | 6.20.1 访问控制 | 1050 | ac | 流量日志 |

## 日志通用格式

- 基本格式为 `key="value"` 形式的键值对日志。
- 日志头部字段（`id`、`version`、`time`、`dev`、`pri`、`type`、`recorder`、`index`、`vsid`）出现在各类日志中；`vsid=` 之后为各日志类型自定义字段。
- 根据 `type=` 与 `recorder=` 可唯一确定日志格式；本次范围仅保留 `recorder=admin` 与 `recorder=ac` 两类。

## 日志头字段（第4节）

### 源字段定义

> 列与源 PDF 字段表一致：`关键字` / `名称` / `值类型` / `说明`。

| 关键字 | 名称 | 值类型 | 说明 |
| --- | --- | --- | --- |
| id | ID | 字符串 | 日志标识，固定为”NGTOS” |
| version | 版本号 | 字符串 | 小数点前面数字表示大的日志版本，小数点后面数字表示小的日志改动 |
| time | 时间 | 字符串 | 格式为“yyyy-mm-ddhh:mm:ss”，24小时制 |
| dev | 设备 | 字符串 | 设备名称，或虚系统名称 |
| pri | 优先级 | 数值 | 相应的优先级数值对应的含义 |
| type | 类型 | 字符串 | type字段为小写。相应的类型对应的含义： "mgmt" --管理日志 "admin" --管理员日志 "admin_config" --操作管理员日志 "pf" --本机服务 "ac" --访问控制 "vpn" --IPSECVPN "user_auth" --用户认证 "ips" --入侵防御 "ids" --IDS联动 "url_filter" --URL过滤 "data_filter" --内容过滤 "file_block" --文件过滤 "ha" --高可用性 "streamav" --病毒过滤 "ads_clean" --ADS "session" --连接 "abnormal_threat" --行为分析 "apt" --高级可持续攻击防御 "ctrlsess" --连接限制 "ipmac" --IPMAC绑定 "pf_rule" --黑名单 "firmware_update" --固件升级 "rules_update" --规则库升级 "license" --license升级 "linkbak" --链路备份 "interface" --接口链路状态 "neighbor" --IPv6地址冲突检测 "cpu_monitor" --CPU占用率 "memory_monitor" --内存占用率 "disk_monitor" --磁盘占用率 "cputemp_monitor" --CPU温度日志 "systemp_monitor" --系统温度日志 "dualpower_monitor" --双路电源监控日志 "recover" --服务监控日志 "waf" --waf "spam" --邮件安全 "nat" --网络地址转换 "sslvpn_system" --SSLVPN系统配置 "sslvpn_na" --SSLVPN全网接入 |
| recorder | 模块名 | 字符串 | 产生此条日志的模块名称（API的module参数），具体定义见第7节 |
| index | 类型索引 | 数值 | 标识某种日志格式的唯一标识: 目前发往日志服务器的日志包含该字段 |
| vsid | 虚系统号 | 数值 | 为不小于0的整数，范围：0~4095 |

> 字段行数：9。

## 管理员登陆（topas_firewall_admin）

- 原表名 / log_type 标识：`topas_firewall_admin`
- 日志中文名：管理员登陆日志
- 文档章节：6.2.1 管理员登陆（`LOG_TYPE_ADMIN`，`recorder="admin"`）
- index：`2010`；recorder：`admin`；type 示例：`admin`
- 日志级别：`NGTOS_LOG_INFO`
- 日志类别（业务初判）：终端日志

### 原始日志样例

英文：

```text
id="NGTOS" version="V3.2294.23037_NGFW.1_R" time="2020-04-13 15:33:24" dev="TopsecOS" pri="6" type="admin" recorder="admin" index="2010" vsid="0" user="superman" src="127.0.0.1" op="local login" method="Serial" result="success" description="login success"
```

中文：

```text
id="NGTOS" version="V3.2294.23037_NGFW.1_R" time="2020-04-12 11:16:59" dev="TopsecOS" pri="6" type="管理员日志" recorder="admin" index="2010" vsid="0" user="superman" src="192.168.105.156" op="本地认证" method="WEBUI" result="成功" description="登录成功"
```

### 源字段定义

> 日志体字段（除日志头）；列与源 PDF 字段表一致：`关键字` / `名称` / `值类型` / `说明`。

| 关键字 | 名称 | 值类型 | 说明 |
| --- | --- | --- | --- |
| user | 管理员名称 | 字符串 | 管理员名称 |
| src | 源地址 | 字符串 | 管理员登陆IP地址 |
| op | 操作 | 枚举 | 管理员登入登出操作：<br>英文：<br>local login<br>external login<br>logout<br>中文：<br>本地认证<br>外部认证<br>退出 |
| method | 登陆方式 | 枚举 | 管理员登陆客户端方式：<br>英文：<br>TP<br>Serial<br>SSH<br>CLI<br>TELNET<br>WEBUI<br>EXPORT<br>SSO<br>中文：<br>TP<br>串口<br>SSH<br>CLI<br>TELNET<br>WEBUI<br>EXPORT<br>单点登录 |
| result | 结果 | 枚举 | 配置命令执行结果<br>英文：<br>success<br>failed<br>中文：<br>成功<br>失败 |
| description | 描述 | 字符串 | 描述信息 |

> 字段行数：6。

## 访问控制（topas_firewall_ac）

- 原表名 / log_type 标识：`topas_firewall_ac`
- 日志中文名：访问控制日志
- 文档章节：6.20.1 访问控制（`LOG_TYPE_AC`，`recorder="ac"`）
- index：`1050`；recorder：`ac`；type 示例：`ac`
- 日志级别：`NGTOS_LOG_INFO`
- 日志类别（业务初判）：流量日志

### 原始日志样例

英文：

```text
id="NGTOS" version="V3.2294.23041_NGFW.1_R" time="2020-04-15 17:28:06" dev="TopsecOS_180" pri="6" type="ac" recorder="ac" index="1050" vsid="0" vsys_name="root_vsys" policyid="15435" policyname="fw412144024" protoname="UDP" src="192.168.105.176" sport="5246" dst="10.105.136.180" dport="12222" action="accept" appname="unknown" user="unknown"
```

中文：

```text
id="NGTOS" version="V3.2294.23041_NGFW.1_R" time="2020-04-13 20:01:52" dev="TopsecOS_180" pri="6" type="访问控制日志" recorder="ac" index="1050" vsid="0" vsys_name="root_vsys" policyid="15435" policyname="fw412144024" protoname="UDP" src="192.168.105.203" sport="1534" dst="192.168.105.255" dport="1534" action="允许" appname="unknown" user="unknown"
```

### 源字段定义

> 日志体字段（除日志头）；列与源 PDF 字段表一致：`关键字` / `名称` / `值类型` / `说明`。

| 关键字 | 名称 | 值类型 | 说明 |
| --- | --- | --- | --- |
| vsys_name | 虚系统名 | 字符串 | 虚系统名称 |
| policyid | 策略号 | 字符串 | 命中的策略对象ID |
| policyname | 策略名称 | 字符串 | 命中的策略名 |
| protoname | 协议号 | 字符串 | 协议号（注：该字段不同模块使用不同）<br>访问控制该字段是自己设置，取值如下：<br>ICMP<br>IGMP<br>GGP<br>IP in IP<br>TCP<br>UDP<br>HMP<br>RDP<br>RSVP<br>GRE<br>ESP<br>AH<br>NARP<br>IPv6-ICMP<br>IPv6-NoNxt<br>IPv6-Opts<br>OSPF<br>VRRP<br>L2TP<br>ISIS<br>CRTP<br>CRUDP<br>SCTP<br>UDPLite<br>MPLS-in-IP |
| src | 源地址 | 字符串 | 会话的源地址 |
| sport | 源端口号 | 字符串 | 会话的源端口 |
| dst | 目的地址 | 字符串 | 会话的目的地址 |
| dport | 目的端口号 | 字符串 | 会话的目的端口 |
| action | 动作 | 字符串 | 动作描述：<br>英文：<br>accept<br>auth<br>deny<br>中文：<br>允许<br>认证<br>阻断 |
| appname | 应用名字 | 字符串 | 应用名字，AI模块识别出的应用名字 |
| user | 用户名 | 字符串 | 用户名 |

> 字段行数：11。

## 源提取说明

- 字段表通过 `pdfplumber.find_tables()` / `extract_tables()` 从源 PDF 第4节（日志头）、6.2.1（管理员登陆）、6.20.1（访问控制）抽取。
- 跨页/跨单元格换行按源 PDF 列内合并；枚举域保留 PDF 原文换行结构。
- 原始日志样例摘自 PDF 6.2.1 / 6.20.1 日志示例（英文与中文各一条）。
- 本次仅纳入已有 `rules.md` 子目录对应的 2 类日志，其余日志类型暂不写入。
