# TopWAF 2.0 原始日志说明

来源文档：`1-doc/waf2.0日志格式文档-v2.0.docx`（TopWAF 2.0 日志格式规范，基于 v3.2294.2075.1_waf_R_upt 及后续版本）。

日志格式：`key="value"` 键值对 Syslog 风格文本日志。

## 拟生成日志类型清单

| 原表名 | 日志中文名 | recorder | type 示例 | 日志类别 |
| --- | --- | --- | --- | --- |
| `topas_waf_traffic_log` | 流量日志 | `waf_traffic` | `waf` | 流量日志 |
| `topas_waf_attack_log` | 攻击日志 | `waf_attack` | `waf` | 告警日志 |
| `topas_waf_virus_log` | 防病毒日志 | `virus` | `waf` | 告警日志 |
| `topas_waf_tamper_log` | 防篡改日志 | `waf_tamper` | `waf` | 告警日志 |
| `topas_waf_ddos_log` | DDoS日志 | `ads_attack` | `waf` | 告警日志 |
| `topas_waf_ac_log` | 访问控制日志 | `ac` | `ac` | 流量日志 |
| `topas_waf_admin_log` | 管理员登录日志 | `admin` | `管理员登录日志` | 终端日志 |
| `topas_waf_mgmt_log` | 管理日志 | `config` | `mgmt` | 终端日志 |
| `topas_waf_debug_log` | 调试日志 | `waf_debug` | `waf` | 终端日志 |
| `topas_waf_pf_log` | 策略日志（本机服务日志） | `pf` | `pf` | 终端日志 |
| `topas_waf_interface_log` | 接口链路日志 | `interface` | `system` | 终端日志 |
| `topas_waf_disk_monitor_log` | 磁盘监控日志 | `disk_monitor` | `system` | 终端日志 |
| `topas_waf_firmware_log` | 固件升级日志 | `firmware` | `system` | 终端日志 |
| `topas_waf_ha_log` | HA状态信息日志 | `ha` | ` system` | 终端日志 |
| `topas_waf_cpu_monitor_log` | CPU监控日志 | `cpu_monitor` | `system` | 终端日志 |
| `topas_waf_memory_monitor_log` | 内存监控日志 | `memory_monitor` | `system` | 终端日志 |
| `topas_waf_license_log` | license升级日志 | `license` | `system` | 终端日志 |

## 流量日志

- 原表名 / log_type 标识：`topas_waf_traffic_log`
- 日志中文名：流量日志
- recorder：`waf_traffic`
- type 示例：`waf`
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
id="ngtos" version="2.1" hiredate ="2018-09-25 11:09:48" dev="TopsecOS" pri="warning" type="waf" recorder="waf_traffic" vsid="0" client_ip="192.168.104.24" sport="64443" server_ip="192.168.104.92" dport="80" protocol="http" server="test" host="192.168.104.92" url="/ecshop/data/brandlogo/1240803062307572427.gif" http_args="-" http_method="GET" http_useragent="Mozilla/5.0 (Windows NT 6.1; WOW64; rv:48.0) Gecko/20100101 Firefox/48.0" http_status="304" http_referer="http://192.168.104.92/ecshop/" real_ip="192.168.104.24" upstream="489" downstream="203"
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串ngtos |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 时间 |  |
| dev | 硬件设备 | 字符串 | TopsecOS |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 | waf |
| recorder | 日志记录模块 | 字符串 |  |
| vsid | 虚系统id | 无符号整数 |  |
| client_ip | 客户端源ip | 字符串 |  |
| sport | 客户端端口 | 无符号整数 |  |
| server_ip | 服务器ip | 字符串 |  |
| dport | 服务器端口 | 无符号整数 |  |
| protocol | 协议 | 字符串 | （http，https） |
| server | 服务器名字 | 字符串 |  |
| host | Host头 | 字符串 |  |
| url | URL | 字符串 |  |
| http_args | 参数 | 字符串 |  |
| http_method | 请求方法 | 字符串 |  |
| http_useragent | 发起请求的应用程序名称 | 字符串 |  |
| http_status | 状态码 | 字符串 |  |
| http_referer | Referer首部 | 字符串 |  |
| real_ip | 真实ip地址 | 字符串 |  |
| upstream | 接收字节 | 无符号整数 |  |
| downstream | 发送字节 | 无符号整数 |  |

### 备注

- 当流量日志的总长度接近或超过1024字节时，会对日志中的host、url、http_args、http_useragent、http_referer字段中的值进行截断，同时加上"…"表示该字段部分值被省略了。
- 日志字段的值中如果包含双引号 '"' ，将会使用反斜杠对其进行转义成 '\"'。

## 攻击日志

- 原表名 / log_type 标识：`topas_waf_attack_log`
- 日志中文名：攻击日志
- recorder：`waf_attack`
- type 示例：`waf`
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
id="ngtos" version="2.1" hiredate ="2018-09-25 11:11:30" dev="TopsecOS" pri="warning" type="waf" recorder="waf_attack" vsid="0" client_ip="192.168.104.24" sport="64544" server_ip="192.168.104.92" dport="80" protocol="http" server="test" host="192.168.104.92" url="/ecshop/data/brandlogo/1240803412367015368.gif" http_args="-" http_method="GET" http_useragent="Mozilla/5.0 (Windows NT 6.1; WOW64; rv:48.0) Gecko/20100101 Firefox/48.0" http_status="403" http_referer="http://192.168.104.92/ecshop/?and%201=(select%20count(*)%20from%20master.dbo.sysobjects%20where%20xtype%20=%20%27x%27%20and%2..." real_ip="192.168.104.24" severity="High" event_type="ATTACK_SQLI" rule_id="1040020" action="deny" action_data="-" msg="SQL SELECT Statement Anomaly Detection Alert" http_detail="Matched Data:  http://192.168.104.92/ecshop/?and 1=(select count(*) from master.dbo.sysobjects where xtype = 'x' and name = '..." reqhdr="-" rsphdr="-"
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串ngtos |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 时间 |  |
| dev | 硬件设备 | 字符串 | TopsecOS |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 | waf |
| recorder | 日志记录模块 | 字符串 |  |
| vsid | 虚系统id | 无符号整数 |  |
| client_ip | 客户端源ip | 字符串 |  |
| sport | 客户端端口 | 无符号整数 |  |
| server_ip | 服务器ip | 字符串 |  |
| dport | 服务器端口 | 无符号整数 |  |
| protocol | 协议 | 字符串 |  |
| server | 服务器名字 | 字符串 |  |
| host | Host头 | 字符串 |  |
| url | URL | 字符串 |  |
| http_args | 参数 | 字符串 |  |
| http_method | 请求方法 | 字符串 |  |
| http_useragent | 发起请求的应用程序名称 | 字符串 |  |
| http_status | 状态码 | 字符串 |  |
| http_referer | Refer首部 | 字符串 |  |
| real_ip | 真实ip地址 | 字符串 |  |
| severity | 攻击级别 | 字符串 |  |
| event_type | 攻击类型 | 字符串 | ATTACK_UNKNOWN,ATTACK_XSS,ATTACK_SCANNER, ATTACK_SQLI,ATTACK_OSI,ATTACK_RFI,ATTACK_DIR,ATTACK_LEAKAGE,ATTACK_LDAP, ATTACK_OTHER,ATTACK_XPATH,ATTACK_SSI,ATTACK_SERVER,ATTACK_WEBSHELL,      ATTACK_USER,          ATTACK_ANOMALIES,     ATTACK_VIOLATIONS,    ATTACK_POLICY,        ATTACK_ROBOTS,        ATTACK_CSRF,          ATTACK_COOKIE,        ATTACK_ANTI_STEALING, ATTACK_ACL,           ATTACK_BRUTE_FORCE,    |
| rule_id | 规则id | 字符串 |  |
| action | 动作 | 字符串 | 继续:跳过当前规则，继续执行后续检测警告:警告不阻断阻断:阻断改连接阻断不记日志:阻断连接但不记录日志临时跳转:临时跳转至url允许:允许该请求，后续规则不检测永久跳转:永久跳转至url丢弃:丢弃该链接 |
| action_data | 攻击信息 | 字符串 | 跳转页面或者错误页面 |
| msg | 描述信息 | 字符串 |  |
| http_detail | 攻击详细信息 | 字符串 |  |
| reqhdr | http请求头信息 | 字符串 | "-" |
| rsphdr | http响应头信息 | 字符串 | "-" |

### 备注

- 当攻击日志的总长度接近或超过1024字节时，会对日志中的host、url、http_args、http_useragent、http_referer、action_data、msg、http_detail字段中的值进行截断，同时加上"…"表示该字段部分值被省略了。
- 日志字段的值中如果包含双引号 '"' ，将会使用反斜杠对其进行转义成 '\"'。

## 防病毒日志

- 原表名 / log_type 标识：`topas_waf_virus_log`
- 日志中文名：防病毒日志
- recorder：`virus`
- type 示例：`waf`
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
id="ngtos" version="2.1" hiredate="2019-07-02 14:53:58" dev="TopsecOS" pri="emergent" type="waf" recorder="virus" vsid="0" client_ip="172.15.85.20" sport="36285" server_ip="172.15.85.1" dport="80" protocol="http" server="pro1" host="" url="/upload_file.php" http_args="-" http_method="POST" http_useragent="Mozilla/5.0 (X11; Ubuntu; Linux i686; rv:11.0) Gecko/20100101 Firefox/11.0" http_status="403" http_referer="http://172.15.85.1/upload.html" real_ip="172.15.85.20"action="deny" action_data="-" filename="/SE/waf/upload_cache/aaron.zip"
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串ngtos |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 时间 |  |
| dev | 硬件设备 | 字符串 | TopsecOS |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 | waf |
| recorder | 日志记录模块 | 字符串 |  |
| vsid | 虚系统id | 无符号整数 |  |
| client_ip | 客户端源ip | 字符串 |  |
| sport | 客户端端口 | 无符号整数 |  |
| server_ip | 服务器ip | 字符串 |  |
| dport | 服务器端口 | 无符号整数 |  |
| protocol | 协议 | 字符串 |  |
| server | 服务器名字 | 字符串 |  |
| host | Host头 | 字符串 |  |
| url | URL | 字符串 |  |
| http_args | 参数 | 字符串 |  |
| http_method | 请求方法 | 字符串 |  |
| http_useragent | 发起请求的应用程序名称 | 字符串 |  |
| http_status | 状态码 | 字符串 |  |
| http_referer | Refer首部 | 字符串 |  |
| real_ip | 真实ip地址 | 字符串 |  |
| action | 动作 | 字符串 | 继续:跳过当前规则，继续执行后续检测警告:警告不阻断阻断:阻断改连接阻断不记日志:阻断连接但不记录日志临时跳转:临时跳转至url允许:允许该请求，后续规则不检测永久跳转:永久跳转至url丢弃:丢弃该链接 |
| action_data | 攻击信息 | 字符串 | 跳转页面或者错误页面 |
| filename | 检测到的病毒文件名称 | 字符串 |  |

### 备注

- 当攻击日志的总长度接近或超过1024字节时，会对日志中的host、url、http_args、http_useragent、http_referer、action_data、msg、http_detail字段中的值进行截断，同时加上"…"表示该字段部分值被省略了。
- 日志字段的值中如果包含双引号 '"' ，将会使用反斜杠对其进行转义成 '\"'。

## 防篡改日志

- 原表名 / log_type 标识：`topas_waf_tamper_log`
- 日志中文名：防篡改日志
- recorder：`waf_tamper`
- type 示例：`waf`
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
id="ngtos" version="2.1" hiredate ="2018-09-25 14:56:13" dev="TopsecOS" pri="warning" type="waf" recorder="waf_tamper" vsid="0" event="1" domain="test" ip="192.168.104.24" filename="/config"
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串ngtos |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 时间 |  |
| dev | 硬件设备 | 字符串 | TopsecOS |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 | waf |
| recorder | 日志记录模块 | 字符串 |  |
| vsid | 虚系统id | 无符号整数 |  |
| event | 事件类型 | 无符号整数 | 1  文件删除2  文件添加4  文件篡改9  文件删除\|文件恢复12 文件篡改\|文件恢复16 签名错误18 文件添加\|签名错误 |
| domain | 防篡改策略名称 | 字符串 |  |
| ip | 服务器ip | 字符串 |  |
| filename | 文件名称 | 字符串 |  |

## DDoS日志

- 原表名 / log_type 标识：`topas_waf_ddos_log`
- 日志中文名：DDoS日志
- recorder：`ads_attack`
- type 示例：`waf`
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
id="ngtos" version="2.1" hiredate ="2018-09-25 11:09:51" dev="TopsecOS" pri="warning" type="waf" recorder="ads_attack" vsid="0" cur_time="2018-09-25 11:09:51" policy_name="12" zone_name="test" attack_type="http concur connection flood" attack_status="continue" cur_cfg_value="2" unit="conns" service="" src_addr_list="" total_packets="22" total_bytes="0" defense_method="" attack_packets="0" attack_bytes="0" action="detect" attack_msgs=""
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串ngtos |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 时间 |  |
| dev | 硬件设备 | 字符串 | TopsecOS |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 | waf |
| recorder | 日志记录模块 | 字符串 |  |
| vsid | 虚系统id | 无符号整数 |  |
| cur_time | 上报时间 | 时间字符串 |  |
| policy_name | 策略名称 | 字符串 |  |
| zone_name | Zone名称 | 字符串 |  |
| attack_type | 攻击类型 | 字符串 | http-flood, http-uri-cc, http-new-connection-flood, http-concur-connection-flood, http-mixed-attack,https-flood, https-new-connection-flood, https-concur-connection-flood, https-mixed-attack |
| attack_status | 攻击状态 | 字符串 | 开始，结束，持续中 |
| cur_cfg_value | 当前检查阀值 | 无符号整数 |  |
| unit | 阀值单位 | 字符串 |  |
| service | 服务 | 字符串 |  |
| src_addr_list | 攻击源地址列表 | 字符串 |  |
| total_packets | 总数据包数 | 无符号整数 |  |
| total_bytes | 总数据字节数 | 无符号整数 |  |
| defense_method | 防御手段 | 字符串 |  |
| attack_packets | 攻击数据包数 | 无符号整数 |  |
| attack_bytes | 攻击数据字节数 | 无符号整数 |  |
| action | 动作 | 字符串 | 检测/阻断 |
| attack_msgs | 攻击信息 | 字符串 | 攻击特征信息 |

## 访问控制日志

- 原表名 / log_type 标识：`topas_waf_ac_log`
- 日志中文名：访问控制日志
- recorder：`ac`
- type 示例：`ac`
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
id="ngtos" version="2.1" hiredate="2019-07-03 02:08:09" dev="root_vsys" pri="information" type="ac" recorder="ac" vsid="0" vsys_name="root_vsys" policyid="8032" protoid="17" src="192.168.104.41" sport="137" dst="192.168.104.255" dport="137" action="permit" appname="unknown" user="unknown"
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串 |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 时间 |  |
| dev | 硬件设备 | 字符串 |  |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 | ac |
| recorder | 日志记录模块 | 字符串 | ac |
| vsid | 虚系统id | 无符号整数 |  |
| vsys_name | 虚拟系统名称 | 字符串 |  |
| policyid | 策略id | 无符号整数 |  |
| protoid | 协议id | 无符号整数 |  |
| src | 源地址 | 字符串 |  |
| sport | 源端口 | 无符号整数 |  |
| dst | 目的地址 | 字符串 |  |
| dport | 目的端口 | 无符号整数 |  |
| action | 动作 | 字符串 | 允许/禁止 |
| appname | 程序名 | 字符串 |  |
| user | 用户名 | 字符串 |  |

## 管理员登录日志

- 原表名 / log_type 标识：`topas_waf_admin_log`
- 日志中文名：管理员登录日志
- recorder：`admin`
- type 示例：`管理员登录日志`
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
id="ngtos" version="2.1" hiredate ="2018-09-25 14:41:26" dev="TopsecOS" pri="information" type=" admin" recorder=" admin" vsid="0" user="superman" src="192.168.104.24" op="login" method="WEBUI" result="1000" description="login success."
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串ngtos |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 时间 |  |
| dev | 硬件设备 | 字符串 | TopsecOS |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 | 管理员登录日志 |
| recorder | 日志记录模块 | 字符串 |  |
| vsid | 虚系统id | 字符串 |  |
| user | 用户名 | 字符串 |  |
| vsys_name | 虚系统名称 | 字符串 |  |
| src | 源地址 | 字符串 |  |
| op | 管理员操作方式 | 字符串 | (login,logout) |
| method | 登录方式 | 字符串 | （ssh,telnet,webui..） |
| result | 登录结果 | 字符串 |  |
| description | 描述信息 | 字符串 |  |

## 管理日志

- 原表名 / log_type 标识：`topas_waf_mgmt_log`
- 日志中文名：管理日志
- recorder：`config`
- type 示例：`mgmt`
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
id="ngtos" version="2.1" hiredate ="2018-09-25 11:10:47" dev="TopsecOS" pri="information" type="mgmt" recorder="config" vsid="0" user="superman" src="192.168.104.24" result="0" msg="waf server-policy modify name 12 enable on traffic-log on deploy-mode bridge address 192.168.104.92 port 80 vhost-group \"\" security-policy safety_priority alarm-policy \"\" anti-tamper \"\" error-page default ip-group \"\" mode enable smartmode off autolearn off process-response on case-sensitive off argument-separator and cookie-version 0 realip-header \"\" ssl off certfile \"\" ddos-enable off ddos-zone test"
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串ngtos |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 时间 |  |
| dev | 设备名称 | 字符串 | 设备名称 |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 | 管理员配置日志 |
| recorder | 记录模块 | 字符串 |  |
| vsid | 虚系统id | 字符串 |  |
| user | 用户名 | 字符串 |  |
| src | 源地址 | 字符串 |  |
| result | 登录结果 | 字符串 |  |
| msg | 配置描述信息 | 字符串 |  |

### 备注

- 日志字段的值中如果包含双引号 '"' ，将会使用反斜杠对其进行转义成 '\"'。

## 调试日志

- 原表名 / log_type 标识：`topas_waf_debug_log`
- 日志中文名：调试日志
- recorder：`waf_debug`
- type 示例：`waf`
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
id="ngtos" version="2.1" hiredate ="2018-09-25 11:09:53" dev="TopsecOS" pri="information" type="waf" recorder="waf_debug" vsid="0" modname="AntiTamper" level="info" msg="Domain = test:Network connection failed "
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串ngtos |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 时间 |  |
| dev | 设备名称 | 字符串 | 设备名称 |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 |  |
| recorder | 记录模块 | 字符串 |  |
| vsid | 虚系统id | 字符串 |  |
| modname | 模块 | 字符串 |  |
| level | 级别 | 字符串 | 紧急，警告，严重，错误，警示，通知，信息，调试 |
| msg | 调试信息 | 字符串 |  |

## 策略日志（本机服务日志）

- 原表名 / log_type 标识：`topas_waf_pf_log`
- 日志中文名：策略日志（本机服务日志）
- recorder：`pf`
- type 示例：`pf`
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
id="ngtos" version="2.1" hiredate ="2018-09-25 13:53:26" dev="TopsecOS" pri="debug" type="pf" recorder="pf" vsid="0" src="192.168.104.3" dst="192.168.104.37" sport="59338" dport="445" smac="24:be:05:0d:07:d5" dmac="00:16:31:f5:00:6a" proto="6" sdev="vlan.0010" op="deny"
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串ngtos |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 字符串 |  |
| dev | 设备名称 | 字符串 | 设备名称 |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 |  |
| recorder | 记录模块 | 字符串 |  |
| vsid | 虚系统id | 字符串 |  |
| src | 源地址 | 字符串 |  |
| dst | 目的地址 | 字符串 |  |
| sport | 源端口 | 字符串 |  |
| dport | 目的端口 | 字符串 |  |
| smac | 源mac地址 | 字符串 |  |
| dmac | 目的mac地址 | 字符串 |  |
| proto | 协议类型 | 字符串 |  |
| sdev | 服务设备名称 | 字符串 |  |
| op | 该服务的处理方式 | 字符串 | （deny，permit） |

## 接口链路日志

- 原表名 / log_type 标识：`topas_waf_interface_log`
- 日志中文名：接口链路日志
- recorder：`interface`
- type 示例：`system`
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
id="ngtos" version="2.1" hiredate ="2018-09-25 11:48:30" dev="TopsecOS" pri="alarm" type="system" recorder="interface" vsid="0" interface="feth2" op="up" speed="100 Mbps" duplex="Full Duplex"
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串ngtos |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 字符串 |  |
| dev | 设备名称 | 字符串 | 设备名称 |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 |  |
| recorder | 记录模块 | 字符串 |  |
| vsid | 虚系统id | 字符串 |  |
| interface | 接口名称 | 字符串 |  |
| op | 操作 | 字符串 |  |
| speed | 速率 | 字符串 |  |
| duplex | 双工模式 | 字符串 |  |

> 系统运行日志包含接口链路日志、固件升级日志、HA状态信息日志、CPU监控日志、内存监控日志、磁盘监控日志、license升级日志；Web 界面合并显示，远程 Syslog 仍按各 recorder 原格式发送。

## 磁盘监控日志

- 原表名 / log_type 标识：`topas_waf_disk_monitor_log`
- 日志中文名：磁盘监控日志
- recorder：`disk_monitor`
- type 示例：`system`
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
id="ngtos" version="2.1" hiredate ="2018-09-25 14:47:38" dev="TopsecOS" pri="alarm" type="system" recorder="disk_monitor" vsid="0" msg="disk occupancy rate too high"
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串ngtos |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 字符串 |  |
| dev | 设备名称 | 字符串 | 设备名称 |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 |  |
| recorder | 记录模块 | 字符串 |  |
| vsid | 虚系统id | 字符串 |  |
| msg | 磁盘监控信息 | 字符串 |  |

## 固件升级日志

- 原表名 / log_type 标识：`topas_waf_firmware_log`
- 日志中文名：固件升级日志
- recorder：`firmware`
- type 示例：`system`
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
id="ngtos" version="2.1" hiredate ="2018-09-26 10:11:19" dev="TopsecOS" pri="notice" type="system" recorder="firmware" vsid="0" op="update" result="0" msg="update success."
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串ngtos |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 字符串 |  |
| dev | 设备名称 | 字符串 | 设备名称 |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 |  |
| recorder | 记录模块 | 字符串 |  |
| vsid | 虚系统id | 字符串 |  |
| op | 操作 | 字符串 | 操作方式 |
| result | 结果 | 字符串 | 操作结果 |
| msg | 固件升级信息 | 字符串 |  |

## HA状态信息日志

- 原表名 / log_type 标识：`topas_waf_ha_log`
- 日志中文名：HA状态信息日志
- recorder：`ha`
- type 示例：` system`
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
id="ngtos" version="1.0" hiredate ="2015-02-05 17:29:35" dev="TopsecOS" pri="alarm" type=" system" recorder="ha" vsid="0" msg="group 99 status priority changed from 65000 to 64980"
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串ngtos |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 字符串 |  |
| dev | 设备名称 | 字符串 | 设备名称 |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 |  |
| recorder | 记录模块 | 字符串 |  |
| vsid | 虚系统id | 字符串 |  |
| msg | HA状态信息 | 字符串 |  |

## CPU监控日志

- 原表名 / log_type 标识：`topas_waf_cpu_monitor_log`
- 日志中文名：CPU监控日志
- recorder：`cpu_monitor`
- type 示例：`system`
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
id="ngtos" version="2.1" hiredate ="2018-09-26 11:25:40" dev="TopsecOS" pri="alarm" type="system" recorder="cpu_monitor" vsid="0" msg="cpu occupancy rate too high"
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串ngtos |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 字符串 |  |
| dev | 设备名称 | 字符串 | 设备名称 |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 |  |
| recorder | 记录模块 | 字符串 |  |
| vsid | 虚系统id | 字符串 |  |
| msg | CPU监控信息 | 字符串 |  |

## 内存监控日志

- 原表名 / log_type 标识：`topas_waf_memory_monitor_log`
- 日志中文名：内存监控日志
- recorder：`memory_monitor`
- type 示例：`system`
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
id="ngtos" version="2.1" hiredate ="2018-09-26 11:25:40" dev="TopsecOS" pri="alarm" type="system" recorder="memory_monitor" vsid="0" msg="memory occupancy rate too high"
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串ngtos |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 字符串 |  |
| dev | 设备名称 | 字符串 | 设备名称 |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 |  |
| recorder | 记录模块 | 字符串 |  |
| vsid | 虚系统id | 字符串 |  |
| msg | 内存监控信息 | 字符串 |  |

## license升级日志

- 原表名 / log_type 标识：`topas_waf_license_log`
- 日志中文名：license升级日志
- recorder：`license`
- type 示例：`system`
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
id="ngtos" version="1.0" hiredate ="2017-06-01 15:01:37" dev="TopsecOS" pri="notice" type="system" recorder="license" vsid="0" op="update" result="0" msg="update success."
```

### 源字段定义

| 字段 | 说明 | 值 | 备注 |
| --- | --- | --- | --- |
| id | 平台名称 | 字符串ngtos |  |
| version | ngtos平台版本号 | 字符串 |  |
| hiredate | 日志记录时间 | 字符串 |  |
| dev | 设备名称 | 字符串 | 设备名称 |
| pri | 日志级别 | 字符串 |  |
| type | 日志类型 | 字符串 |  |
| recorder | 记录模块 | 字符串 |  |
| vsid | 虚系统id | 字符串 |  |
| op | 操作 | 字符串 | 操作方式 |
| result | 结果 | 字符串 | 操作结果 |
| msg | license升级信息 | 字符串 |  |
