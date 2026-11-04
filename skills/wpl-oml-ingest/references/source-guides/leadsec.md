# 网御星云 / Leadsec Power-V 安全网关日志说明
来源文档：`1-doc/power-v_3611日志格式.doc`（安全网关 3.6.1.1 / 日志格式手册 VERSION 0.3.0）。
发送方式：Syslog；日志编码：UTF-8。

## 拟生成日志类型清单

> 按文档 UTM 安全**事件**类章节生成（不拆配置子操作）。配置类「病毒防护日志/AV策略增删」等不纳入本次事件映射。

| 原表名 | 日志中文名 | 文档章节 | logtype | 日志类别 |
| --- | --- | --- | --- | --- |
| `leadsec_ips_event_log` | 入侵防护事件日志 | 2.7.11 入侵防护事件日志 | 16 | 告警日志 |
| `leadsec_av_event_log` | 病毒防护事件日志 | 2.7.9 病毒防护事件日志 | 7 | 告警日志 |
| `leadsec_virus_file_quarantine_log` | 病毒文件隔离事件日志 | 2.7.22 病毒文件隔离事件日志 | 14 | 告警日志 |
| `leadsec_virus_host_quarantine_log` | 病毒主机隔离事件日志 | 2.7.23 病毒主机隔离事件日志 | 15 | 告警日志 |
| `leadsec_waf_event_log` | Web应用防护攻击事件日志 | 2.7.26.1 Web应用防护攻击事件日志 | 29 | 告警日志 |

## 公共格式说明

- 公共域示例：`devid` / `date` / `dname` / `logtype` / `pri` / `ver` / `fwlog`
- 私有域常见键：`mod` / `act` / `dsp_msg` / `result` / `user` 等（见文档 1.7）
- 安全事件日志多为 `key=value` 空格分隔；优先级 `pri` 与 `severity` 含义不同

### logtype 与本次日志对应（摘自 1.5）

| logtype | 说明 |
| --- | --- |
| 7 | 病毒防护日志 |
| 14 | 病毒隔离日志 |
| 15 | 主机隔离日志 |
| 16 | 入侵防御日志 |
| 29 | WAF日志 |

## 入侵防护事件日志

- 原表名 / log_type 标识：`leadsec_ips_event_log`
- 日志中文名：入侵防护事件日志
- 文档章节：2.7.11 入侵防护事件日志
- 源 logtype：`16`；mod/eventtype：`ips` / `IPS`
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
devid=0 date="2012/07/19 00:14:09" dname=Themis logtype=16 pri=4 ver=0.3.0 user="" mod=ips eventtype=IPS eventname="UserDefine sina_alert" severity=1 dsp_msg="检测到攻击: sina_alert; 类型: UserDefine " protocol=TCP srcaddr=10.1.5.200 srcport=56085 destaddr=119.84.71.211 destport=80 srcregion="HOST" destregion="CN-中国" app=HTTP repeated=1 eventdetails="/1245758104/50/1300244013/0" action="drop" if="市场部" fwlog=0
```

### 源字段定义

> 列与源手册字段说明一致：`字段名` / `类型` / `描述`。

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | %d | 设备类型，值为0 |
| date | %s | 日志产生时间，形如yyyy/mm/dd hh:mm:ss的串 |
| dname | %s | 设备名 |
| logtype | %d | 值为16，表示入侵防御事件日志 |
| pri | %d | 值为4，表示警告 |
| ver | %s | 日志版本，如0.3.0 |
| user | %s | 用户名 |
| mod | %s | 模块名，本模块为ips |
| eventtype | %s | 事件类型，IPS |
| eventname | %s | 入侵防护事件名称 |
| severity | %s | 系统受威胁程度：高 / 中 / 低 |
| dsp_msg | %s | Detect IPS attack 威胁与类型描述文本 |
| protocol | %s | 协议类型：TCP / UDP / ICMP / IGMP / IP / OTHER |
| srcaddr | %s | 源IP地址 |
| srcport | %d | 源端口号 |
| destaddr | %s | 目的IP地址 |
| destport | %d | 目的端口号 |
| srcregion | %s | 源国家 |
| destregion | %s | 目的国家 |
| app | %s | 应用 |
| repeated | %d | 重复次数 |
| eventdetails | %s | 威胁入侵的路径，路径名长度上限为64字节 |
| action | %s | drop：丢弃；accept：通过；block：阻断 |
| if | %s | 链路别名，如eth0的别名为“市场部” |
| fwlog | %d | 代表产品类型的字段，0表示防火墙 |

> 字段行数：25。

## 病毒防护事件日志

- 原表名 / log_type 标识：`leadsec_av_event_log`
- 日志中文名：病毒防护事件日志
- 文档章节：2.7.9 病毒防护事件日志
- 源 logtype：`7`；mod/eventtype：`av` / `AV`
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
devid=0 date="2012/07/19 00:14:09" dname=Themis logtype=7 pri=4 ver=0.3.0 user="" mod=av eventtype=AV eventname="Trojan PSW.Jianghu.ei" severity=高 dsp_msg="发现病毒: PSW.Jianghu.ei; 类型: Trojan" protocol=TCP srcaddr=2.2.2.200 srcport=80 destaddr=10.1.5.200 destport=61795 srcregion="美国" destregion="英国" app=HTTP repeated=1 eventdetails="病毒库/病毒/avExample5.exe.a" action="drop" if="" fwlog=0
```

### 源字段定义

> 列与源手册字段说明一致：`字段名` / `类型` / `描述`。

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | %d | 设备类型，值为0 |
| date | %s | 日志产生时间，形如yyyy/mm/dd hh:mm:ss的串 |
| dname | %s | 设备名 |
| logtype | %d | 值为7，表示AV病毒防护事件日志 |
| pri | %d | 值为4，表示警告 |
| ver | %s | 日志版本，如0.3.0 |
| user | %s | 用户名 |
| mod | %s | 模块名，本模块为av |
| eventtype | %s | 事件类型，AV |
| eventname | %s | 事件名称，由病毒类型和病毒名构成 |
| severity | %s | 系统受威胁程度：高 / 中 / 低 |
| dsp_msg | %s | 病毒文件名与病毒类型描述文本，如Trojan、backdoor等 |
| protocol | %s | 协议类型：TCP / UDP / ICMP / IGMP / IP / OTHER |
| srcaddr | %s | 源IP地址 |
| srcport | %d | 源端口号 |
| destaddr | %s | 目的IP地址 |
| destport | %d | 目的端口号 |
| srcregion | %s | 源国家 |
| destregion | %s | 目的国家 |
| app | %s | 应用 |
| repeated | %d | 重复次数 |
| eventdetails | %s | 病毒文件的路径（支持中、英文），路径名长度上限为64字节 |
| action | %s | drop：丢弃；accept：通过；block：阻断 |
| if | %s | 链路别名，如eth0的别名为“市场部” |
| fwlog | %d | 代表产品类型的字段，0表示防火墙 |

> 字段行数：25。

## 病毒文件隔离事件日志

- 原表名 / log_type 标识：`leadsec_virus_file_quarantine_log`
- 日志中文名：病毒文件隔离事件日志
- 文档章节：2.7.22 病毒文件隔离事件日志
- 源 logtype：`14`；mod/eventtype：`vq` / `病毒隔离`
- 日志类别（业务初判）：告警日志
- 说明：文档字段表将 eventtype 误写为 eventype；样例与格式串使用 eventtype。

### 原始日志样例

```text
Feb 26 03:23:19 Themis asdeamon: devid=0 date="2012/02/26 03:23:19" dname=Themis logtype=14 pri=4 ver=0.3.0 eventtype=病毒隔离 eventname="隔离文件 : email_2012_2_26_3_23_14_483926.eml" mod=vq protocol=SMTP srcaddr=172.16.189.128 srcport=4026 destaddr=172.168.1.102 destport=25 fwlog=0
```

### 源字段定义

> 列与源手册字段说明一致：`字段名` / `类型` / `描述`。

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | %d | 设备类型，值为0 |
| date | %s | 日志产生时间，形如yyyy/mm/dd hh:mm:ss的串 |
| dname | %s | 设备名 |
| logtype | %d | 值为14，表示病毒隔离模块 |
| pri | %d | 值为4，表示警告 |
| ver | %s | 日志版本，如0.3.0 |
| eventtype | %s | 病毒隔离（文档字段表亦写作eventype） |
| eventname | %s | 具体隔离病毒文件名称 |
| mod | %s | 模块名，本模块为vq |
| protocol | %s | 协议类型：TCP / UDP / ICMP / IGMP / IP / OTHER |
| srcaddr | %s | 源IP地址 |
| srcport | %d | 源端口号 |
| destaddr | %s | 目的IP地址 |
| destport | %d | 目的端口号 |
| eventdetails | %s | 病毒文件的路径（支持中、英文），路径名长度上限为64字节 |
| action | %s | drop：丢弃；accept：通过；block：阻断 |
| if | %s | 链路别名，如eth0的别名为“市场部” |
| fwlog | %d | 代表产品类型的字段，0表示防火墙 |

> 字段行数：18。

## 病毒主机隔离事件日志

- 原表名 / log_type 标识：`leadsec_virus_host_quarantine_log`
- 日志中文名：病毒主机隔离事件日志
- 文档章节：2.7.23 病毒主机隔离事件日志
- 源 logtype：`15`；mod/eventtype：`vh / 主机隔离` / `-`
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
Aug 16 16:09:56 themis block_monitor: devid=0 date="2017/08/16 16:09:56" dname=themis logtype=15 pri=5 ver=0.3.0 mod=主机隔离 act=添加 result=0 user="root" dsp_msg="主机隔离：添加黑名单，ip为10.1.5.200 " fwlog=0
```

### 源字段定义

> 列与源手册字段说明一致：`字段名` / `类型` / `描述`。

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | %d | 设备类型，值为0 |
| date | %s | 日志产生时间，形如yyyy/mm/dd hh:mm:ss的串 |
| dname | %s | 设备名 |
| logtype | %d | 值为15，表示病毒主机隔离事件日志 |
| pri | %d | 值为4/5 |
| ver | %s | 日志版本，如0.3.0 |
| mod | %s | 模块名，文档示例为vh/主机隔离 |
| act | %s | 动作，如add/添加 |
| result | %d | 0：成功，1：失败 |
| user | %s | 当前用户名称 |
| dsp_msg | %s | 主机隔离添加黑名单描述文本 |
| fwlog | %d | 代表产品类型的字段，0表示防火墙 |

> 字段行数：12。

## Web应用防护攻击事件日志

- 原表名 / log_type 标识：`leadsec_waf_event_log`
- 日志中文名：Web应用防护攻击事件日志
- 文档章节：2.7.26.1 Web应用防护攻击事件日志
- 源 logtype：`29`；mod/eventtype：`WAF / Web应用防护` / `WAF`
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
Mar 26 17:59:58 themis event: devid=0 date="2014/03/26 17:59:58" dname=themis logtype=29 pri=4 ver=0.3.0 user="" mod="Web应用防护" eventtype=WAF eventname="跨站脚本攻击" severity=中 dsp_msg="检测到攻击:跨站脚本攻击" protocol=TCP srcaddr=10.1.5.200 srcport=3746 destaddr=211.152.122.22 destport=80 srcregion="HOST" destregion="CN-中国" app=HTTP repeated=1 eventdetails="/?yyy=zz%0aand%0dxxx=1" action="丢弃" if="" fwlog=0
```

### 源字段定义

> 列与源手册字段说明一致：`字段名` / `类型` / `描述`。

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | %d | 设备类型，值为0 |
| date | %s | 日志产生时间，形如yyyy/mm/dd hh:mm:ss的串 |
| dname | %s | 设备名 |
| logtype | %d | 值为29，表示Web应用防护事件日志 |
| pri | %d | 值为4，表示警告 |
| ver | %s | 日志版本，如0.3.0 |
| user | %s | 用户名 |
| mod | %s | 模块名，WAF/Web应用防护 |
| eventtype | %s | 事件类型，WAF |
| eventname | %s | 攻击事件名称，如XSS（跨站攻击）、（疑似）Microsoft Sql Server注入/Oracle/DB2/Mysql/Other DB注入 |
| severity | %s | 系统受威胁程度：高 / 中 / 低 |
| dsp_msg | %s | 攻击事件名称描述文本 |
| protocol | %s | 协议类型：TCP / UDP / ICMP / IGMP / IP / OTHER |
| srcaddr | %s | 来源IP地址 |
| srcport | %d | 源端口号 |
| destaddr | %s | 目的IP地址 |
| destport | %d | 目的端口号 |
| srcregion | %s | 源国家 |
| destregion | %s | 目的国家 |
| app | %s | 应用 |
| repeated | %d | 重复次数 |
| eventdetails | %s | 具体的攻击类型详情，长度上限为64字节；为URL |
| action | %s | drop：丢弃；accept：通过；block：阻断 |
| if | %s | 链路别名，如eth0的别名为“市场部” |
| fwlog | %d | 代表产品类型的字段，0表示防火墙 |

> 字段行数：25。

