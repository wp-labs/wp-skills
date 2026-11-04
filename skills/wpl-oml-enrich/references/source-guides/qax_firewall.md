# 奇安信/网神 SecGate3600 防火墙 Syslog 日志说明

来源文档：
- `1-doc/奇安信智慧防火墙系统 syslog日志格式说明【6.1.13】.pdf`
- `1-doc/网神SecGate3600防火墙V3.6.6.0 (-6.1.15、6.90.15、6.91.15、61.1.15、60.1.15)-Syslog日志格式说明V1.0(20241030).pdf`

本文以 V1.0 多版本说明为主，6.1.13 文档用于历史版本参考。PDF 中一条日志是完整的 `key="value"` 记录；分页和换行仅属于排版，不能作为日志边界。以下样例按跨页内容拼接，未将分页截断当作样例结束。

## 日志类型

| 日志类型 | type/action 取值 |
| --- | --- |
| 操作日志 | operate |
| 系统日志 | system |
| 流量日志 | traffic、traffic-end |
| 域名日志 | dns |
| URL 过滤日志 | url |
| 邮件过滤日志 | mail |
| 内容日志 | content |
| 行为日志 | behavior |
| 威胁日志 | threat |
| 即时通讯日志 | im |
| SSL 解密日志 | sslproxy、decrypt |
| NAT444 日志 | nat444 |

## 源字段定义与完整样例

### 原始日志样例

```text
devid="3"
dname="NSG"
serial="1b09459e14fa49ac4d6d41d8254b9d1bc7dfef06"
module="syslog"
severity="debug"
type="url"
session_id="1"
time="1495093983"
addr_src="1.2.3.4"
addr_dst="1.2.3.5"
nataddr_src="500::"
nataddr_dst="::"
natport_src="48132"
natport_dst="0"
proto="TCP" focus_type="focus"
action="drop"
session_time="0"
sess_nth="4"
sess_dev_id="0"
port_src="13568"
port_dst="20480"
user_src="src-user"
user_dst="dst-user" locale_src="" locale_dst="" _
interface_src="ge1"
interface_dst="ge2"
zone_src="trustti"
zone_dst="untrust"
appname="test_app"
rule="rule" profile="" non_standard_port="" app_category="test_app_ca litego" app_risk="1" asset_os_src="test_sasset" asset_os_dst="test_dasset" asset_name_src="test_sas_name" asset_name_dst="test_das_name" asset_type_src="test_sasset_type" asset_type_dst="test_dasset_type"
url="www.baidu.com/index.php?id=1" url_category="webpage" url_sub_type="" url_content_type="text/html"
```

### 源字段定义（PDF 第 11 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | int | 设备id |
| dname | string | 设备名称 |
| serial | string | 设备序列号 |
| module | string | 产生日志的模块 |
| severity | string | 日志级别：emerg、alert、crit、err、warning、 notice、info、debug |
| vsys | string | 虚系统名称，如根vsys的名称为root-vsys |
| type | string | 日志类型：traffic-end、threat、url、mail、content0、 behavior、dns、im |
| session_id | unsigned int | 会话id |
| time | unsigned int | 生成syslog日志的时间 i |
| duration | unsigned int | l 会话持续时间 |
| addr_src | string | 源ip：ipv4，ipv6 |
| addr_dst | string | 目的ip：ipv4，ipv6 |
| nataddr_src | string | nat的源ip地址：ipv4或者ipv6 |
| nataddr_dst | string | nat的目的ip地址：ipv4或者ipv6 |
| port_src | unsigned int | 源端口 |
| port_dst | unsigned int | 目的端口 |

### 源字段定义（PDF 第 12 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| natport_src | unsigned int | nat的源端口 |
| natport_dst | unsigned int | nat的目的端口 |
| action | string | 动作。不同日志的action字段取值不 同，每种日志的 action字段取值说明请参见表 3-2公共信息action字 段取值说明。 |
| appname | string | 应用 |
| rule | string | 规则 |
| proto | string | 协议 |
| session_time | unsigned int | 会话重用次数 |
| sess_nth | unsigned int | 会话序列号 |
| sess_dev_id | unsigned int | 无 |
| zone_src | string | 源安全域 0 |
| zone_dst | string | 目的安全域 i |
| locale_src | string | t 源国家/地区 |
| locale_dst | string | 目的国家/地区 |
| user_src | string | 源用户 |
| user_dst | string | 目的用户 |
| app_category | string | 应用分类 |
| app_risk | unsigned int | 应用风险：1，2，3，4，5 |
| asset_os_src | string | 源资产OS |
| asset_os_dst | string | 目的资产OS |
| asset_name_src | string | 源资产名称 |
| asset_name_dst | string | 目的资产名称 2 |
| asset_type_src | string | 源资产类型 |
| asset_type_dst | string | 目的资产类型 |
| focus_type | string | 重点关注：YES，NO |
| profile | string | 策略名 |
| non_standard_port | string | 非标准端口 |

### 源字段定义（PDF 第 14 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | int | t 设备id |
| dname | string | 设备名称 |
| serial | string | 设备序列号 |
| module | string | 产生日志的模块 |
| vsys | string | 虚系统名称，如根vsys的名称为root-vsys |
| type | string | 日志类型：operate |
| time | unsigned int | 生成syslog日志的时间 |
| user | string | 配置日志的用户 |
| from | string | 配置日志产生的位置：web，cli，local，SMAC，skylar 5 terminal，cloud |
| addr_src | string | 登录时的ip地址：ipv4或者ipv6 |
| msg | string | 英文详情 |
| msg_cn | string | 中文详情 |

### 原始日志样例

```text
devid="3"
dname="NSG"
serial="9907987c702d4fb6288c73ef9967b93c2aacfeb6"
type="operate"
addr_src="172.24.148.188"
vsys="root-vsys" from="WEB"
module="address-obj"
time="1624267252" user="admin"
msg_cn="添加地址对象范围条目，名称： [13.13.13.0]，类型：[包含]，开始地址：[13.13.13.1]，结束： 5 2 [13.13.13.200]" msg="Add object address range item, 0 2 name:[13.13.13.0], type:[include], start:[13.13.13.1], end:[13.13.13.200]"
```

### 源字段定义（PDF 第 15 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | int | 设备id |
| dname | string | 设备名称 5 |
| serial | string | 设备序列号 2 |
| module | string | 产生日志的模块 |
| severity | string | 日志级别：emerg、alert、crit、err、warnings、notice、 info、debug |
| vsys | string | 虚系统名称，如根vsys的名称为root-vsys |
| type | string | 日志类型：system |
| time | unsigned int | 生成syslog日志的时间 |
| msg | string | 英文详情 |
| msg_cn | string | 中文详情 |

### 原始日志样例

```text
devid="3"
dname="NSG"
serial="9907987c702d4fb6288c73ef9967b93c2aacfebh6"
module="inf"
severity="err"
vsys="root-vsys"
type="system" i l
time="1624267252"
msg="ADSL-pppoe : timeout waiting for PADO packetes, max times 3, timeout 40s"
msg_cn="ADSL- pppoe:接收PADO 报文时，最大重传次数是 3 次，超时时间 40秒 "
```

### 源字段定义（PDF 第 16 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| interface_src | string | 入接口 |
| interface_dst | string | 出接口 |
| bytes_sent | unsigned long long | 发送流量（B） |
| bytes_received | unsigned long long | 接收流量（B） |
| bytes_sent | unsigned long long | 流量（B） |
| pkts_sent | unsigned long long | 发送数据包 |
| pkts_received | unsigned long long | 接收数据包 2 |
| pkts_sent | unsigned long long | 数据包 |
| sess_num | unsigned int | 会话数 |
| from_tunnel | string | 源隧道 |
| to_tunnel | string | 目的隧道 |
| deny_type | string | 拒绝类型 |
| profile | string | 连接限制策略名 |
| decrypt_rule | string | 解密策略名 |
| honeypot_rule_name | string | 蜜罐策略名 |
| honeypot_drainage_type | string | 蜜罐导流类型 2 |
| sfc_rule_name | string | 引流策略名 |
| sfc_name | string | 服务链名称 |
| sfc_mode | string | 服务链模式：代理(主)，代理( 子)，普通，非服 务链 |
| sfc_online | string | 串接链 |
| sfc_sniffer | string | 旁路链 |
| ztna_rule | string | ZTNA策略名称 |
| ztna_gateway | string | ZTNA网关名称 |

### 原始日志样例

```text
devid="3"
dname="NSG" _
serial="8c151d31ad23faa027b5858bc23ff8e7365baeeu2t"
module="flow"
severity="info"
vsys="root-vsys" type= "traffic-end"
session_id="731095"
time="1577362268" durationli="121"
addr_src="192.168.10.100"
addr_dst="62.207.132.137"
nataddr_src="::"
nataddr_dst="::"
port_src="55147"
port_dst="445"
natport_src="0"
natport_dst="0"
action="deny"
appname="SMB"
rule="deny-445"
proto="TCP"
session_time="0"
sess_nth="0"
sess_dev_id="0"
zone_src="B 网-测试"
zone_dst="to_ops_外网" locale_src="内网" locale_dst="荷兰"
user_src=""
user_dst="" app_category="APP_NETWORK" app_risk="3" asset_os_src="" asset_os_dst="" asset_name_src="" asset_name_dst="" asset_type_src="" asset_type_dst="" focus_type="NO" profile="" non_standard_port="NO"
interface_src="s1ge1"
interface_dst="s1ge2" bytes_sent="0" bytes_received="0" _ pkts_sent="0" pkts_received="0" total_sess="0" from_tunnel="" to_tunnel="" honeypot_rule_name="" honeypot_drainaugte _type="" sfc_rule_name="" sfc_name="" sfc_mode="" sfc_onlsine="" sfc_sniffer="" ztna_gateway= "" ztna_rule= ""
```

### 源字段定义（PDF 第 18 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| timestamp | string | DNS报文接收时间戳（有效值13位） |
| dns_len | unsigned int | DNS报文长度 |

### 原始日志样例

```text
devid="3"
dname="NSG"
serial="fd2375d176580d9380ed79817570004882718a2e"
module="dns"
severity="info"
vsys="root-vsys"
type="dns"
session_id="38643"
time="1579420240"
duration="0"
addr_src="12.12.12.120"
addr_dst="13.13.13.200"
nataddr_src="13.13.13.254"
nataddr_dst="::"
port_src="5353"
port_dst="5353"
natport_src="0"
natport_dst="0"
action="permit"5
appname="DNS"
rule="111"
proto="UDP"
session_time="633"
sess_nth="1"
sess_dev_id="0"
zone_src=""
zone_dst="" 2 _ locale_src="内网" locale_dst="美国"
user_src="" user_d sit="" t app_category="APP_NETWORK" app_risk="4" asseth_os_src="" asset_os_dst="" asset_name_src="" asset_name_dnst="" i l asset_type_src="" asset_type_dst="" focus_type="NO" profile="" non_standard_port="YES" dns_domain="www.test.com" dns_host="13.13.13.100" dns_type="A" dns_cname="" dns_ttl="60" dns_rcode="0" dns_mx="" dns_txt="" dns _resp=”query” dns_trans_id=” ” timestamp=” ”dns_len=
```

### 源字段定义（PDF 第 18 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| direction | string | 方向 |
| content_type | string | 类型 |
| filename | string | 文件名称 |
| filetype | string | 文件类型 |
| keyword | string | 关键字 |
| filename | string | 内容留存 |

### 原始日志样例

```text
devid="3"
dname="NSG"
serial="0128e9579af5554ade3d4c25e06608c86ddli 80bd1"
module="content"
severity="info"
vsys="root-vsys"
type="content"
session_id="844720"
time="1565231176"
duration="0"
addr_src="22.1.1.52"
addr_dst="21.1.1.56"
nataddr_src="23.1.1.57"
nataddr_dst="::"
port_src="5486"
port_dst="80"
natport_src="5486"
natport_dst="0"
action="log"
appname="HTTP"
rule="BPS-IPV4-APP"
proto="TCP"
session_time="1392"
sess_nth="1"
sess_dev_id="0"
zone_src="BPS_CLIENT_IPV4"
zone_dst="BPS_SERVER_IPV4" locale_src="美国" locale_dst=" 美国"
user_src=""
user_dst="" app_category="APP_NETWORK" app_risk="1" asset_os_src="" asset_os_dst="" asset_name_src="" asset_name_dst="" asset_type_src="" _ asset_type_dst="" focus_type="YES" profile="" non_standard_port="NO" direction="download" content_type="file" filename="/" filetype="html" keywsord="" saved_filename=""
```

### 源字段定义（PDF 第 19 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| direction | string | 方向 |
| mail_from | string | 发件人 |
| mail_to | string | 邮件的mailto字段 |
| mail_subject | string | 邮件主题 |
| mail_cc | string | 抄送 |
| real_receiver | string | 邮件准确的收件人 |
| mail_date | string | 邮件日期 |

### 原始日志样例

```text
devid="3"
dname="NSG" _
serial="caa283cb660c7c6d5a4292861853395a30f8dd3uati "
module="mail-filter"
severity="info"
vsys="root-vsys"
type="mail"
session_id="92573"
time="1565231181" duration=l"i0"
addr_src="12.12.12.120"
addr_dst="13.13.13.110"
nataddr_src="::"
nataddr_dst="::"
port_src="29894"
port_dst="25"
natport_src="0"
natport_dst="0"
action="log"
appname="SMTP"
rule="BPS-IPV6-APP"
proto="TCP"
session_time="2505"
sess_nth="3"
sess_dev_id="0"
zone_src="BPS_CLIENT"
zone_dst="BPS_SERVER" locale_src="" locale_dst=""
user_src=""
user_dst="" app_category="APP_NETWORK" app_risk="5" asset_os_src="" asset_os_dst="" asset_name_src="" asset_name_dst="" asset_type_src="" asset_type_dst="" focus_type="YES" profile="" non_standard_port="NO" direction="send" - 5 mail_from="sender@example.com" _ mail_to="recipient@example.com" mail_subject="" mail_ccg="" real_receiver="recipient@example.com" mail_date="Fri,t i18 Jun 2021 10:36:05 +0800"
```

### 原始日志样例

```text
devid="3"
dname="NSG"
serial="0128e9579af5554ade3d4c25e06608c86dd80bd1" module="url"
severity="info"
vsys="root-vsys"
type="url"
session_id="826908"
time="1565179937"
duration="0"
addr_src="172.24.238.1"
addr_dst="180.163.251.208" _
nataddr_src="192.168.55.1"
nataddr_dst="::"
port_src="t6i1204"
port_dst="80"
natport_src="61204"
natport_dst="0"
action="log"
appname="Webbrowsing"
rule="PC-TO-INTERNE Ti-APP" l
proto="TCP"
session_time="1225"
sess_nth="0"
sess_dev_id="0"
zone_src="trust"
zone_dst="untrust" locale_src="内网" locale_dst="上海市"
user_src=""
user_dst="" app_category="APP_INTERACTION" app_risk="1" asset_os_src="" asset_os_dst="" asset_name_src="" asset_name_dst="" asset_type_src="" asset_type_dst="" focus_type="NO" profile="" non_standard_port="NO"
url="www.test.com" url_category="Shopping" url_sub_type="1" url_content_type="" url_user_agent="mozilla/5.0 (windows nt 6.1; win64; x64; rv:88.0) gecko/20100101 firefox/88.0" url_mime_type="" - 5
```

### 源字段定义（PDF 第 21 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| behavior_proto | string | 行为协议 |
| behavior_command | string | 行为类型 |

### 原始日志样例

```text
devid="3"
dname="NSG"
serial="0128e9579af5554ade3d4c25e06608c86ddli80bd1"
module="access-control"
severity="info"
vsys="root-vsys"
type="behavior"
session_id="635620"
time="1565179934"
duration="0"
addr_src="172.24.238.1"
addr_dst="211.95.50.57"
nataddr_src="192.168.55.1"
nataddr_dst="::"
port_src="61187"
port_dst="80"
natport_src="61187"
natport_dst="0"
action="log"
appname="HTTP"
rule="PC-TO-INTERNET-APP"
proto="TCP"
session_time="1711"
sess_nth="1"
sess_dev_id="0"
zone_src="trust"
zone_dst="untrust" locale_src="内网" locale_dst="上海市"
user_src=""
user_dst="" app_category="APP_NETWORK" app_risk="1" asset_os_src="" asset_os_dst="" asset_name_src="" asset_name_dst="" 5 asset_type_src="" asset_type_dst="" focus_type="YES" prof2ile="" non_standard_port="NO" behavior_proto="HTTP" behavior_command="POST"
```

### 源字段定义（PDF 第 22 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| direction | string | 方向 |
| attacker_ip | string | 攻击者ip：ipv4或者ipv6 0 |
| victim_ip | string | 受害者ip：ipv4或者ipv6 |
| attack_name | string | 攻击者名 |
| victim_name | string | 受害者名称 |
| sample_name | string | 样本名称 |
| threat_name | string | 威胁名称 |
| threat_type | string | 威胁类型  表示“漏洞防护（vulner）”  表示“防间谍软件（spyware）”  表示“反病毒（anti-virus）”  表示“攻击防护（Attack_Defend）”；  表示“情报检测（Intelligence_Detection）”  表示“其它（other）” 2  表示“域名黑名单（Domain_black_list）”  表示“地址黑名单（Addresses_black_l isit）” t  表示“IPMAC绑定防护（IPMAC_bihnd_defend）”  表示“DHCP防护（DHCP_sno oiping_defend）” l |
| threat_id | unsigned long long | 威胁id |
| severity | string | 威胁严重级别：high，medium，low |
| last_hit_num | unsigned int | 攻击数 |
| filename | string | 文件名称 |
| url | string | URL |
| dns_domain | string | 域名 |

### 源字段定义（PDF 第 23 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| detail | string | 详细信息 |
| detail_zh | string | 中文详细信息 |
| sample_type | string | 样本类型 |
| sample_md5 | string | 样本md5 |
| sample_sha1 | string | 样本sha1 |
| threat_class | string | 威胁子分类 包括“其它攻击（other）”、“缓冲区溢出 （buffer_overflow）”、“跨站脚本 （cross_site_script）”、“恶意扫描（scan）”、 “SQL注入（sql_injection）”、“木马后门 （trojan_backdoor）”、“病毒蠕虫 （virus_worm）”、“WEB攻击（web_attack）”、 “僵尸网络（botnet）”、“协议异常 （protocol_anomaly）”、“间谍软件自定义签名 2 （spyware_signature）”、“漏洞自定义签名 2 （vulner_signature）”、“跨站请求伪造 （cross_site_request_forgery）”、“文件t包i含 （file_inclusion）”、“文件读取（file_hread）”、 “目录遍历攻击（directory_traversaln）”、“敏感信 息泄露（sensitive_information_disc losure）”、“暴 力破解（brute-forec）”、“代码执行漏洞 （code_execution）”、“命令行执行漏洞 （command_execution）”、“弱口令 （weak_password）”、“上传漏洞利用 （upload_exploits）”、“webshell上传 （webshell_upload）”、“webshell利用 （webshell_exploits）”、“定向攻击（APT）”、 “勒索软件（ransomware）”、“黑市工具 （black_market_tools）”、“远控木马 （remote_access_trojan）”、“窃密木马 （stealing_information_trojan）”、“网络蠕虫 （network_worms）”、“流氓推广 5 （rogue_promotion）”、“其它事件 0 （other_event）” |
| detect_method | string | 检测方式 |
| sample_save | string | 样本留存 |
| malicious_type | string | 恶意类型 |
| ioc_id | string | 情报ID |
| disposal_id | string | 处置ID |
| cve_id | string | CVE编号 |
| popularity | string | 流行度 |
| confidence | string | 可信度：高，中，低 |
| filepath | string | 文件路径 |

### 源字段定义（PDF 第 24 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| last_hit_num | unsigned int | 最后攻击数 |

### 原始日志样例

```text
devid="3"
dname="NSG"
serial="9907987c702d4fb6288c73ef9967b93c2aacfeb6"
vsys="root-vsys"
time="1624325739"
type="threat"
session_id="309257"
module="av"
severity="warning"
duration="0"
addr_src="12.12.12.120"
addr_dst="13.13.13.110"
nataddr_src="::"
nataddr_dst="::"
port_src="62455"
port_dst="49174"
natport_src="0"
natport_dst="0"
action="log"
appname="FTP"
rule="any"
proto="TCP"
session_time="82"
sess_dev_id="0"
sess_nth="0"
zone_src=""
zone_dst="" locale_src="美国" locale_dst="美国" user=""
user_dst="" _ app_category="APP_NETWORK" app_risk="5" asset_osn_src="" t asset_os_dst="" asset_name_src="" asset_name_dst= "" asset_type_src="" asset_type_dst="" focus_type="NsO" profile="" non_standard_port="NO" direction="" attacker_ip= "13.13.13.110" victim_ip="12.12.12.120" attack_name="" victim_name="" sample_name="" threat_name="Trojan.Win32.FakeFolder.AO" threat_type="anti-virus" last_hit_num="0" filepath="" threat_id="102413" threat_severity="high" hit_num="1" filename="9BBD471DB5AD69F35A2EA612B7CF69CE"
url="" dns_domain=""
msg="av: 102413, Trojan.Win32.FakeFolder.AO"
msg_cn="反病毒: 102413, Trojan.Win32.FakeFolder.AO" sample_type="black" sample_md5="9BBD471DB5AD69F35A2EA612B7CF69CE" sample_sha1="AAAAAAAAAAABCDEFABCDEFAAAAAAAAAAA - 5 AAA0001" threat_class="trojan_backdoor" detect_method="loc2al" malicious_type="" ioc_id="" disposal_id="" cve_id=”CVE- - ” popularity=”CVSS 7.5” confidence="" _
```

### 源字段定义（PDF 第 24 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| im_account | string | IM账号 |

### 源字段定义（PDF 第 25 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| im_action | string | IM动作 |

### 原始日志样例

```text
devid="3"
dname="NSG"
serial="0128e9579af5554ade3d4c25e06608c86dd80bd1"
module="ai"
severity="notice"
vsys="root-vsys"
type="im"
session_id="666051"
time="1565179980"
duration="0"
addr_src="172.24.238.1"
addr_dst="58.60.10.45"
nataddr_src="192.168.55.1"
nataddr_dst="::"
port_src="52372"
port_dst="8000"
natport_src="52372"
natport_dst="0"
action="permit"
appname="QQ_TIM"
rule="PC-TO-INTERNET- 5 APP"
proto="UDP"
session_time="1895"
sess_nth="0"
sess_dev_id="0"
zone_src="trust"
zone_dst="untrust" 2 _ locale_src="内网" locale_dst="广东省深圳市"
user_src=""
user_dst="" app_category="APP_INTERACTION" appu_risk="4" asset_os_src="" asset_os_dst="" asset_name_src=" " asset_name_dst="" asset_type_src="" asset_typel_idst="" focus_type="YES" profile="" non_standard_port="NO" im_account="495799729" im_action="Login"
```

### 源字段定义（PDF 第 25 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | int | 设备id i |
| dname | string | t 设备名称 |
| serial | string | 设备序列号 |
| module | string | 产生日志的模块 |
| severity | string | 日志级别：emerg、alert、crit、err、warning、 notice、info、debug |
| vsys | string | 虚系统名称，如根vsys的名称为root-vsys |
| type | string | 日志类型：traffic-end、threat、url、mail、content、 behavior、dns、im |
| session_id | unsigned int | 会话id |

### 源字段定义（PDF 第 26 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| time | unsigned int | 生成syslog日志的时间 |
| addr_src | string | 源ip：ipv4，ipv6 |
| addr_dst | string | 目的ip：ipv4，ipv6 |
| nataddr_src | string | nat的源ip地址：ipv4或者ipv6 |
| nataddr_dst | string | nat的目的ip地址：ipv4或者ipv6 |
| port_src | unsigned int | 源端口 |
| port_dst | unsigned int | 目的端口 |
| natport_src | unsigned int | nat的源端口 |
| natport_dst | unsigned int | nat的目的端口 |
| session_time | unsigned int | 会话重用次数 |
| sess_nth | unsigned int | 会话序列号 0 |
| sess_dev_id | unsigned int | 无 |
| proto | string | 协议 |
| action | string | 动作：解密，不解密，放行， 丢弃 |
| decrypt_rule | string | 解密策略名称 |
| decrypt_type | string | 解密类型：SSL代理 |
| sni | string | SNI的名称 |
| tls_version_c | string | 和客户端的TLS的版本号 |
| tls_version | string | 和服务器的TLS的版本号 |
| cipher_0c | string | 和客户端握手的算法 |
| cipher | string | 和服务器握手的算法 |
| session_reuse_c | string | 和客户端会话复用：是或否 0 |
| session_reuse | string | 和服务端会话复用：是或否 i |
| server_cert_trust | string | t 服务器正式是否可信：可信或不可信 |
| server_cert_name | string | 服务器证书名称 |
| serial | string | 服务器证书序列号 |
| server_cert_issuer | string | 服务器证书颁发者 |
| server_cert_validity | string | 服务器证书有效期 |
| issue_type | string | 证书来源：签发或导入 |
| handshake | string | 协商是否成功 |
| handshake_cause | string | 协商失败原因 |

### 源字段定义（PDF 第 27 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| action_cause | string | 动作原因 |

### 原始日志样例

```text
devid="3"
dname="NSG"
serial="0128e9579af5554ade3d4c25e06608c86dd80bd1"
module="syslog"
severity="debug"
vsys="root-vsys"
type="sslproxy"
session_id="1"
time="1660029118"
addr_src="1.2.3.4"
addr_dst="1.2.3.5"
nataddr_src="6.7.8.9"
nataddr_dst="::"
port_src="53"
port_dst="80"
natport_src="1212"
natport_dst="0"
session_time="0"
sess_nth="1"
sess_dev_id="0"
proto="TCP"
action="drop" decrypt_rule="decrypt_rule" 5 decrypt_type="decrypt_type" sni="sni" tls_version_c="tls1.1" tls_version_ ="tls1.2" cipher_c="client cipher" cipher_ ="ser2ver _ cipher" session_reuse_c="YES" session_reuse_ ="NO" server_cert_trust="YES" server_cert_name="server ceurtt i name" server_cert_serial="server cert serila" server_cert_isssuer="server cert issuer" server_cert_validity="server cert validiltiy" issue_type="issue auto or import" handshake="YES" handshake_cause="handshake failed reason" action_cause="action reason"
```

### 源字段定义（PDF 第 27 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| addr_src | string | 源IP |
| nataddr_src | string | 源NAT后IP i |
| nat444_port_start | unsigned short | l 起始端口 |
| nat444_port_end | unsigned short | 结束端口 |
| nat444_type | string | NAT444类型 |
| nat444_port_alloc_type | string | 端口块申请类型 |
| nat444_snat_name | string | 源NAT名称 |

### 原始日志样例

```text
devid="3"
dname="NSG"
serial="2fb6e99721447c0d1abe38807324cbc9a74407fubt"
vsys="root-vsys"
time="1700723210"
type="nat444"
addr_src="192.168.60.60"
nataddr_src="192.168.7li0.70" nat444_port_start="2048" nat444_port_end="2547" nat444_type="port-allocate" nat444_port_alloc_type="dynamic" nat444_snat_name="nat444"
```

## 6.1.13 历史版本字段补充

以下字段来自 6.1.13 版 PDF；与 V1.0 同名字段不表示字段定义发生变化，差异以对应版本为准。

### 历史源字段定义（6.1.13 PDF 第 9 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | int | 设备id i |
| dname | string | t 设备名称 |
| serial | string | 设备序列号 |
| module | string | 产生日志的模块 |
| severity | string | 日志级别：emerg、alert、crit、err、 warning、notice、info、debug |
| vsys | string | 虚系统名称，如根vsys 的名称为root vsys |

### 历史源字段定义（6.1.13 PDF 第 10 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| type | string | 日志类型：traffic-end、thnregat、url、 mail、content、behaviour、 dns、im |
| session_id | unsigned int | 会话id |
| time | unsigned int | 生成syslog日志的时间 |
| duration | unsigned int | 会话持续时间 |
| addr_src | string | 源ip：ipv4，ipv6 |
| addr_dst | string | 目的ip：ipv4，ipv6 |
| nataddr_src | string | nat 的源ip地址：ipv4 或者ipv6 |
| nataddr_dst | string | nat 的目的ip地址：ipv4 或者ipv6 1 |
| port_src | unsigned int | 源端口 2 |
| port_dst | unsigned int | 目的端口 |
| natport_src | unsigned int | nat 的源端口 |
| natport_dst | unsigned int | nat 的目的端口 |
| action | string | 动作 |
| appname | string | 应用 |
| rule | string | 规则 |
| proto | string | 协议 |
| session_time | unsigned int | 会话重用次数 2 |
| sess_nth | unsigned int | 会话序列号 0 |
| sess_dev_id | unsigned int | 无 |
| zone_src | string | 源安全域 |
| zone_dst | string | 目的安全域 |
| locale_src | string | 源国家/地区 |
| locale_dst | string | 目的国家/地区 |
| user_src | string | 源用户 |
| user_dst | string | 目的用户 |

### 历史源字段定义（6.1.13 PDF 第 11 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| app_category | string | 应用分类 i |
| app_risk | unsigned int | t 应用风险：1，2，3，h4，5 |
| asset_os_src | string | 源资产OS |
| asset_os_dst | string | 目的资产OS |
| asset_name_src | string | 源资产名称 |
| asset_name_dst | string | 目的资产名称 |
| asset_type_src | string | 源资产类型 |
| asset_type_dst | string | 目的资产类型 1 |
| focus_type | string | 重点关注：YES，NO 4 |
| profile | string | 策略名 |
| non_standard_port | string | 非标准端口 |

### 历史源字段定义（6.1.13 PDF 第 11 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | int | 设备id |
| dname | string | 设备名称 |
| serial | string | 设备序列号 |
| module | string | 产生日志的模块 |

### 历史源字段定义（6.1.13 PDF 第 12 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| vsys | string | 虚系统名称，如根 vsys 的名称 为groot-vsys i |
| type | string | t 日志类型：operate |
| time | unsigned int | 生成syslog日志的时间 |
| user | string | 配置日志的用户 |
| from | string | 配置日志产生的位置：web，cli，local， SMAC，skylar terminal，cloud |
| addr_src | string | 登录时的ip地址：ipv4 或者ipv6 |
| msg | string | 英文详情 |
| msg_cn | string | 中文详情 1 |

### 历史源字段定义（6.1.13 PDF 第 12 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| devid | int | 设备id |
| dname | string | 设备名称 |
| serial | string | 设备序列号 |
| module | string | 产生日志的模块 |

### 历史源字段定义（6.1.13 PDF 第 13 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| severity | string | 日志级别：emerg、alert、crit、 gerr、 warning、notice、info、debuu t i |
| vsys | string | 虚系统名称，如根 vsys 的名称为root-vsys |
| type | string | 日志类型：system |
| time | unsigned int | 生成syslog日志的时间 |
| msg | string | 英文详情 |
| msg_cn | string | 中文详情 |

### 历史源字段定义（6.1.13 PDF 第 13 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| interface_src | string | 入接口 |
| interface_dst | string | 出接口 |
| bytes_sent | unsigned long long | 发送流量（B） |
| bytes_received | unsigned long long | 接收流量（B） |
| bytes_sent | unsigned long long | 流量（B） |

### 历史源字段定义（6.1.13 PDF 第 14 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| pkts_sent | unsigned long long | 发送数据包 |
| pkts_received | unsigned long long | 接收数据包 |
| pkts_sent | unsigned long long | 数据包 |
| sess_num | unsigned int | 会话数 |
| from_tunnel | string | 源隧道 |
| to_tunnel | string | 目的隧道 1 |
| deny_type | string | 拒绝类型 4 |
| profile | string | 连接限制策略名 |
| decrypt_rule | string | 解密策略名 |
| honeypot_rule_name | string | 蜜罐策略名 |
| honeypot_drainage_type | string | 蜜罐导流类型 |

### 历史源字段定义（6.1.13 PDF 第 15 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| dns_domain | string | 域名 |
| dns_host | string | 域名解析地址：ipv4 或ipv6 |
| dns_type | string | DNS 类型 4 |
| dns_rcode |  | unsigned char DNS 反馈码 |
| dns_ttl | unsigned int | 生存时间 |
| dns_cname | string | CNAME |
| dns_txt | string | DNS 文本查询类型 |
| dns_mx | string | 邮件交换记录 |

### 历史源字段定义（6.1.13 PDF 第 16 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| direction | string | 方向 |
| content_type | string | 类型 |
| filename | string | 文件名称 4 |
| filetype | string | 文件类型 |
| keyword | string | 关键字 |
| filename | string | 内容留存 |

### 历史源字段定义（6.1.13 PDF 第 17 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| direction | string | 方向 |
| mail_from | string | 发件人 |
| mail_to | string | 邮件的mailto 字段 4 |
| mail_subject | string | 邮件主题 |
| mail_cc | string | 抄送 |
| real_receiver | string | 邮件准确的收件人 |
| mail_date | string | 邮件日期 |

### 历史源字段定义（6.1.13 PDF 第 18 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| url | string | URL |
| url_category | string | URL分类 1 |
| url_sub_type | string | URL子分类 |
| content_type | string | URL内容类型 2 |
| url_user_agent | string | 用户代理 |
| url_mime_type | string | 多用途互联网邮件扩 展类型 |

### 历史源字段定义（6.1.13 PDF 第 19 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| behavior_proto | string | 行为协议 |
| behavior_command | string | 行为类型 |

### 历史源字段定义（6.1.13 PDF 第 19 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| direction | string | 方向 |

### 历史源字段定义（6.1.13 PDF 第 20 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| attacker_ip | string | 攻击者ip：ipv4 或者ipv6 i |
| victim_ip | string | t 受害者ip：ipv4 或者iphv6 |
| attack_name | string | 攻击者名 |
| victim_name | string | 受害者名称 |
| sample_name | string | 样本名称 |
| threat_name | string | 威胁名称 |
| threat_type | string | 威胁类型 1，表示“漏洞防护（vulner）” 2，表示“防间谍软件（spyware）”1 3，表示“反病毒（anti-virus）”0 4，表示“攻击防护 （Attack_Defend）”； t i 5，表示“情报检测 （Intelligence_Detection）” 6，表示“其它（other）” 7，表示“域名黑名单 （Domain_black_list）” 8，表示“地址黑名单 （Addresses_black_list）” 9，表示“IPMAC 绑定防护 （IPMAC_bind_defend）” 2 10， 表示“DHCP 防护 4 （DHCP_snooping_defend）2” |
| threat_id | string | 威胁id |
| severity | string | 威胁严重级别：high，nmedium，low |
| last_hit_num | unsigned int | 攻击数 |
| filename | string | 文件名称 |
| url | string | URL |
| dns_domain | string | 域名 |
| detail | string | 详细信息 |

### 历史源字段定义（6.1.13 PDF 第 21 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| detail_zh | string | 中文详细信息 i |
| sample_type | string | t 样本类型 |
| sample_md5 | string | 样本md5 |

### 历史源字段定义（6.1.13 PDF 第 22 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| threat_class | string | 威胁子分类 包括“其它攻击（other） ”、“缓冲 区溢出（buffer_overfnlow）”、“跨站 脚本（cross_site_script）”、“恶意扫 描（scan）”、“SQL 注入 （sql_injection）”、“木马后门 （trojan_backdoor）”、“病毒蠕虫 （virus_worm）”、“WEB攻击 （web_attack）”、“僵尸网络 （botnet）”、“协议异常 （protocol_anomaly）”、“间谍软件自 定义签名（spyware_signature）”、 2 “漏洞自定义签名 4 （vulner_signature）”、“跨站请0求伪 造（cross_site_request_forgergy）”、 “文件包含（file_inclusiont）i”、“文 件读取（file_read）” 、“目录遍历攻 击（directory_traverlsial）”、“敏感信 息泄露 （sensitive_information_disclosure）”、 “暴力破解（brute-forec）”、“代码 执行漏洞（code_execution）”、“命 令行执行漏洞 （command_execution）”、“弱口令 （weak_password）”、“上传漏洞利 用（upload_exploits）”、“webshell 上传（webshell_upload）”、 1 “webshell 利用 2 （webshell_exploits）”、“定 向2攻击 （APT）”、“勒索软件 （ransomware）”、“黑 市工具 （black_market_tools） ”、“远控木马 （remote_access_trojan）”、“窃密木 马（stealing_information_trojan）”、 “网络蠕虫（network_worms）”、 “流氓推广（rogue_promotion）”、 “其它事件（other_event）” |
| detect_method | string | 检测方式 |
| sample_save | string | 样本留存 |

### 历史源字段定义（6.1.13 PDF 第 23 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| malicious_type | string | 恶意类型 i |
| ioc_id | string | t 情报 ID |
| disposal_id | string | 处置 ID |
| confidence | string | 可信度：高，中，低 |
| filepath | string | 文件路径 |
| last_hit_num | unsigned int | 最后攻击数 |

### 历史源字段定义（6.1.13 PDF 第 24 页）

| 字段名 | 类型 | 描述 |
| --- | --- | --- |
| im_account | string | IM 账号 |
| im_action | string | IM 动作 |

