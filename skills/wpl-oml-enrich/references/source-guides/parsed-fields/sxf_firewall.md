# WPL 解析字段汇总：`sxf_firewall`

> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。

- WPL：`models/wpl/sxf_firewall/parse.wpl`
- 样本：`data/in_dat/sxf_firewall/gen.dat`
- 样本 SHA-256：`4850dc702d0fc5421351fe2419f482d3c034bfe58ae774e572bf6227383f34c8`（用于保证重复生成结果可复核）
- 输入：41 条；逐条解析成功：41；失败：0；未运行：0

## 字段汇总

| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |
| --- | --- | ---: | --- | --- |
| `DstZone` | `chars` | 30 | zone1 | 否 |
| `InPackets` | `digit` | 30 | 0 | 否 |
| `PolicyUUID` | `chars` | 30 | OutPackets=0 | 否 |
| `SessionEndCause` | `chars` | 30 | HA sync delete | 否 |
| `SessionType` | `chars` | 30 | At session start | 否 |
| `SourceSystem` | `chars` | 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 40, 41 | public | 是 |
| `SrcZone` | `chars` | 30 | zone0 | 否 |
| `TimeCreated` | `chars` | 30 | 19:17:11 | 否 |
| `_` | `ignore` | 24, 24, 25, 25, 26, 26, 27, 27, 28, 28, 29, 29, 30, 30, 31, 31, 32, 32, 33, 33, 34, 34, 35, 35, 36, 36, 37, 37, 38, 38, 39, 39, 40, 40, 41, 41 | {} | 否 |
| `app` | `chars` | 28 | Activex | 是 |
| `app_cat` | `chars` | 12, 13, 23, 41 | Other；HTTP应用；SSL | 是 |
| `app_name` | `chars` | 7, 8, 9, 10, 11, 12, 13, 23, 27, 29, 30, 41 | 邮件；HTTP；p2p | 是 |
| `cef` | `chars` | 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41 | CEF:0 | 是 |
| `chars` | `chars` | 22, 39 | 日志类型:流量审计, 应用类型:SOAP, 用户名/主机:10.0.34.178, 上行流量(KB):29485, 下行流量(KB):49433, 总流量(KB):78918；traffic audit\|1\|SourceSystem=public app=Other suser=192.168.81.81 out=136 in=136 Bidirectional=272 | 否 |
| `comm_direction` | `chars` | 5, 6, 26 | 外网；Internal network | 是 |
| `destinationTranslatedAddress` | `chars` | 30 | 192.168.254.97 | 否 |
| `destinationTranslatedPort` | `digit` | 30 | 60001 | 否 |
| `dip` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 16, 17, 18, 19, 21, 24, 25, 26, 27, 28, 29, 30, 33, 34, 35, 36, 38 | 11.0.27.5；954f:2588:3600::；240b:803c:8c0:10::5 | 是 |
| `dip_asset_id` | `chars` | 34 | 59682 | 是 |
| `dip_asset_name` | `chars` | 34 | 2001:3CA1:010F:001A:121B:0000:0000:0010 | 是 |
| `domain` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23 | localhost | 是 |
| `dport` | `digit` | 1, 2, 3, 4, 7, 8, 12, 13, 16, 17, 18, 19, 21, 23, 24, 25, 27, 30, 33, 34, 35, 36, 38, 41 | 80；110；135 | 是 |
| `dst_endpoint` | `chars` | 40 | 192.168.254.57:56792 | 是 |
| `end` | `chars` | 30 | 1970-08-23 00:28:28 | 否 |
| `event_id` | `chars` | 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41 | 12；2；3 | 是 |
| `group` | `chars` | 30 | /group13/ | 否 |
| `in` | `digit` | 30 | 0 | 否 |
| `level` | `chars` | 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 40, 41 | 3；5；8 | 是 |
| `login_duration_time` | `digit` | 15, 32 | 1569；60 | 是 |
| `login_time` | `chars, time` | 15, 20, 32, 37 | 2026-01-23 11:00:00；2026-01-23T11:00:00；2023-12-02 09:00:00 | 是 |
| `logoff_time` | `chars` | 15, 32 | 11:00:00；2023-12-02 09:01:00 | 是 |
| `logtype` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 23 | WEB应用防护；WAF应用防护日志；IPS防护日志 | 是 |
| `message` | `chars` | 30, 40 | fw test；Threat deception alert log | 是 |
| `nat_after_ip` | `chars` | 16, 33 | 11.0.27.5；10.90.3.183 | 是 |
| `nat_after_port` | `chars` | 16, 33 | 52977；34556 | 是 |
| `nat_type` | `chars` | 16, 33, 34 | snat；nat46 | 是 |
| `op_action` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 17, 19, 21, 23, 24, 25, 26, 27, 28, 29, 30, 35, 38, 41 | 允许；拒绝；被记录 | 是 |
| `op_info` | `chars` | 14, 20, 31, 37 | OSPF 启用 成功；登录成功；Logging | 是 |
| `op_object` | `chars` | 14, 15, 20, 31, 32, 37 | 启用禁用；注销；SSL VPN | 是 |
| `op_type` | `chars` | 14, 20, 31, 37 | 启用；登录；Bulk operations | 是 |
| `op_user_ip` | `chars` | 14, 15, 20, 31, 32, 37 | 200.200.88.121；192.168.200.199；100.100.88.121 | 是 |
| `origin_alert_cat_name` | `chars` | 1, 2, 3, 4, 5, 6, 17, 19, 21, 24, 25, 26, 35, 36, 38, 40 | 跨站请求伪造；信息泄漏攻击；web漏洞攻击 | 是 |
| `out` | `digit` | 30 | 0 | 否 |
| `policy_name` | `chars` | 1, 3, 5, 7, 9, 10, 12, 17, 21, 23, 24, 25, 26, 27, 28, 29, 30, 35, 38, 41 | waf1；ips2；dos2 | 是 |
| `pri` | `ignore` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41 | {} | 是 |
| `product_name` | `chars` | 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41 | NGAF | 是 |
| `product_ver` | `chars` | 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41 | AF8.0.85；AF8.0.106；AF8.0.90 | 是 |
| `protocol` | `chars` | 3, 4, 16, 18, 25, 30, 33, 34, 36, 40 | tcp；17；UDP | 是 |
| `risk_type` | `chars` | 18 | 1 | 是 |
| `rule_id` | `chars` | 1, 18, 21, 24, 35 | 0；23636；6646 | 是 |
| `service_name` | `chars` | 30 | Travel-Traffic | 是 |
| `severity` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 17, 18, 19, 21, 24, 25, 26, 27, 35, 36, 38, 40 | 低；高；中 | 是 |
| `sid` | `chars` | 17 | 34014989 | 是 |
| `sip` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 16, 17, 18, 19, 21, 23, 24, 25, 26, 27, 28, 29, 30, 33, 34, 35, 36, 38, 40, 41 | 11.0.27.5；240b:813c:8ca:404::1:4f；123.156.13.191 | 是 |
| `sip_asset_id` | `chars` | 34 | 596 | 是 |
| `sip_asset_name` | `chars` | 34 | 2001:3CA1:010F:001A:121B:0000:0000:0011 | 是 |
| `sourceTranslatedAddress` | `chars` | 30 | 10.0.2.10 | 否 |
| `sourceTranslatedPort` | `digit` | 30 | 60000 | 否 |
| `sport` | `digit` | 1, 2, 3, 4, 7, 8, 12, 13, 16, 17, 18, 19, 21, 23, 24, 25, 27, 30, 33, 34, 35, 36, 38, 41 | 7224；1084；80 | 是 |
| `start` | `chars` | 30 | 1970-08-23 00:28:27 | 否 |
| `symbol` | `symbol` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 39 | 日志类型:WEB应用防护；日志类型:WAF应用防护日志；日志类型:IPS防护日志 | 是 |
| `time` | `time` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41 | 2026-09-02T11:00:00；2026-09-02T19:26:41；2026-09-02T20:56:01 | 是 |
| `type` | `chars, symbol` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 40, 41 | fwlog；nat；APT detection | 是 |
| `url` | `chars` | 1, 2, 7, 8, 9, 10, 11, 17, 18, 19, 24, 27, 28, 29, 35, 36 | http://www.sangfor.com/waf.jsp；192.200.41.126/；http://192.200.41.126/repro/adobe_pdf_embedded_exe_nojs.pdf | 是 |
| `user_name` | `chars` | 7, 8, 9, 10, 11, 12, 13, 14, 15, 20, 27, 28, 29, 30, 31, 32, 37 | donnie；(null)；b | 是 |
| `vendor` | `chars` | 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41 | Sangfor | 否 |
| `virus_name` | `chars` | 7, 8, 27 | Backdoor.RmtBomb.2；Heuristics.PDF.ObfuscatedNameObject；Ransom.Win32.Save.a | 是 |
| `virus_type` | `chars` | 7, 8 | 4160744368；2156133424 | 是 |
| `vuln_id` | `chars` | 3, 25, 36 | 1265；11077777；0 | 是 |
| `vuln_name` | `chars` | 3, 4, 25 | "WebCalendar本地文件包含和PHP代码注入漏洞；EXPLOIT HP 智能管理中心 TFTP 服务器模式远程代码执行 1(CVE-2011-1851) | 是 |

## WPL rule 字段声明

| rule | 捕获字段 |
| --- | --- |
| `ad_ddos_attack_log` | `comm_direction`, `dip`, `dport`, `logtype`, `op_action`, `origin_alert_cat_name`, `policy_name`, `protocol`, `severity`, `sip`, `sport` |
| `ad_ddos_attack_log_v2` | `comm_direction`, `dip`, `op_action`, `origin_alert_cat_name`, `policy_name`, `severity`, `sip` |
| `fw_antivirus_virus` | `app_name`, `dip`, `dport`, `logtype`, `op_action`, `origin_alert_cat_name`, `policy_name`, `severity`, `sip`, `sport`, `url`, `user_name`, `virus_name`, `virus_type` |
| `fw_antivirus_virus_v2` | `app_name`, `dip`, `dport`, `op_action`, `policy_name`, `severity`, `sip`, `sport`, `url`, `user_name`, `virus_name` |
| `fw_botnet_log` | `dip`, `dport`, `logtype`, `op_action`, `origin_alert_cat_name`, `policy_name`, `protocol`, `risk_type`, `rule_id`, `severity`, `sid`, `sip`, `sport`, `url` |
| `fw_botnet_log_v2` | `dip`, `dport`, `op_action`, `origin_alert_cat_name`, `policy_name`, `severity`, `sid`, `sip`, `sport`, `url` |
| `fw_ips_protect_log` | `dip`, `dport`, `logtype`, `op_action`, `origin_alert_cat_name`, `policy_name`, `protocol`, `severity`, `sip`, `sport`, `vuln_id`, `vuln_name` |
| `fw_ips_protect_log_v2` | `dip`, `dport`, `op_action`, `origin_alert_cat_name`, `policy_name`, `protocol`, `severity`, `sip`, `sport`, `url`, `vuln_id`, `vuln_name` |
| `fw_ips_pvs_log_v2` | `dip`, `dport`, `origin_alert_cat_name`, `protocol`, `severity`, `sip`, `sport`, `url`, `vuln_id` |
| `fw_local_access_log` | `app_cat`, `app_name`, `dip`, `domain`, `dport`, `logtype`, `op_action`, `policy_name`, `sip`, `sport` |
| `fw_local_access_log_v2` | `app_cat`, `app_name`, `dip`, `dport`, `op_action`, `policy_name`, `sip`, `sport` |
| `fw_mail_security_log` | `dip`, `dport`, `logtype`, `op_action`, `origin_alert_cat_name`, `policy_name`, `rule_id`, `severity`, `sip`, `sport` |
| `fw_mail_security_log_v2` | `dip`, `dport`, `op_action`, `origin_alert_cat_name`, `policy_name`, `rule_id`, `severity`, `sip`, `sport` |
| `fw_nat_log` | `dip`, `dport`, `logtype`, `nat_after_ip`, `nat_after_port`, `nat_type`, `protocol`, `sip`, `sport` |
| `fw_nat_log_v2` | `dip`, `dip_asset_id`, `dip_asset_name`, `dport`, `nat_after_ip`, `nat_after_port`, `nat_type`, `protocol`, `sip`, `sip_asset_id`, `sip_asset_name`, `sport` |
| `fw_service_control` | `app_cat`, `app_name`, `dip`, `dport`, `logtype`, `op_action`, `policy_name`, `sip`, `sport`, `user_name` |
| `fw_service_control_legacy` | `app_cat`, `app_name`, `dip`, `dport`, `logtype`, `op_action`, `sip`, `sport`, `user_name` |
| `fw_service_control_v2` | `app_name`, `dip`, `dport`, `message`, `op_action`, `policy_name`, `protocol`, `service_name`, `sip`, `sport`, `user_name` |
| `fw_ssl_vpn_user_log` | `login_time`, `logtype`, `op_info`, `op_object`, `op_type`, `op_user_ip`, `user_name` |
| `fw_ssl_vpn_user_log_v2` | `login_time`, `op_info`, `op_object`, `op_type`, `op_user_ip`, `user_name` |
| `fw_system_op_log` | `logtype`, `op_info`, `op_object`, `op_type`, `op_user_ip`, `user_name` |
| `fw_system_op_log_v2` | `op_info`, `op_object`, `op_type`, `op_user_ip`, `user_name` |
| `fw_threat_deception_log_v2` | `dst_endpoint`, `message`, `origin_alert_cat_name`, `protocol`, `severity`, `sip` |
| `fw_user_auth_log` | `login_duration_time`, `login_time`, `logoff_time`, `logtype`, `op_object`, `op_user_ip`, `user_name` |
| `fw_user_auth_log_v2` | `login_duration_time`, `login_time`, `logoff_time`, `op_object`, `op_user_ip`, `user_name` |
| `fw_web_app_protect` | `dip`, `dport`, `logtype`, `op_action`, `origin_alert_cat_name`, `policy_name`, `rule_id`, `severity`, `sip`, `sport`, `url` |
| `fw_web_app_protect_v2` | `dip`, `dport`, `op_action`, `origin_alert_cat_name`, `policy_name`, `rule_id`, `severity`, `sip`, `sport`, `url` |
| `fw_web_threat` | `app_name`, `dip`, `dport`, `logtype`, `op_action`, `policy_name`, `sip`, `sport`, `url`, `user_name` |
| `fw_web_threat_v2` | `dip`, `op_action`, `policy_name`, `severity`, `sip`, `url`, `user_name` |
| `fw_website_access` | `app_name`, `dip`, `dport`, `logtype`, `op_action`, `policy_name`, `sip`, `sport`, `url`, `user_name` |
| `fw_website_access_v2` | `app_name`, `dip`, `op_action`, `policy_name`, `severity`, `sip`, `url`, `user_name` |
| `ignore` | （无命名捕获） |
| `ignore_v2` | （无命名捕获） |

## 逐条解析状态

| 样本行 | 状态 | 字段数 | 错误 |
| ---: | --- | ---: | --- |
| 1 | `OK` | 16 |  |
| 2 | `OK` | 14 |  |
| 3 | `OK` | 17 |  |
| 4 | `OK` | 15 |  |
| 5 | `OK` | 13 |  |
| 6 | `OK` | 12 |  |
| 7 | `OK` | 18 |  |
| 8 | `OK` | 17 |  |
| 9 | `OK` | 13 |  |
| 10 | `OK` | 13 |  |
| 11 | `OK` | 12 |  |
| 12 | `OK` | 15 |  |
| 13 | `OK` | 14 |  |
| 14 | `OK` | 11 |  |
| 15 | `OK` | 12 |  |
| 16 | `OK` | 14 |  |
| 17 | `OK` | 16 |  |
| 18 | `OK` | 15 |  |
| 19 | `OK` | 14 |  |
| 20 | `OK` | 12 |  |
| 21 | `OK` | 15 |  |
| 22 | `OK` | 6 |  |
| 23 | `OK` | 13 |  |
| 24 | `OK` | 22 |  |
| 25 | `OK` | 23 |  |
| 26 | `OK` | 19 |  |
| 27 | `OK` | 23 |  |
| 28 | `OK` | 19 |  |
| 29 | `OK` | 19 |  |
| 30 | `OK` | 39 |  |
| 31 | `OK` | 17 |  |
| 32 | `OK` | 18 |  |
| 33 | `OK` | 20 |  |
| 34 | `OK` | 22 |  |
| 35 | `OK` | 22 |  |
| 36 | `OK` | 21 |  |
| 37 | `OK` | 18 |  |
| 38 | `OK` | 20 |  |
| 39 | `OK` | 11 |  |
| 40 | `OK` | 18 |  |
| 41 | `OK` | 19 |  |
