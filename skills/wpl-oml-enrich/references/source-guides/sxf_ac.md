# 深信服 AC 外置 Syslog 导出日志说明

来源文档：`1-doc/AC外置syslog导出日志说明.xlsx`。
发送方式：Syslog；字段表按 XLSX 各工作表原生列结构抽取。

## 拟生成日志类型清单

| 原表名 | 日志中文名 | XLSX 工作表 | 日志类别 |
| --- | --- | --- | --- |
| `ac_url_log` | URL访问网站日志 | URL（访问网站--域名） | 流量日志 |
| `ac_mail_log` | 邮件收发日志 | mail邮件收发 | 流量日志 |
| `ac_chat_log` | IM聊天日志 | chat(聊天) | 流量日志 |
| `ac_post_log` | 发帖发微博日志 | 发帖发微博 | 流量日志 |
| `ac_file_audit_log` | 文件审计日志 | 文件审计日志 | 终端日志 |
| `ac_login_log` | 登陆注销日志 | 登陆注销 | 终端日志 |
| `ac_admin_op_log` | 管理员操作日志 | 管理员操作日志 | 终端日志 |
| `ac_other_behavior_log` | 其他行为日志 | 其他行为日志 | 流量日志 |
| `ac_traffic_log` | 流量日志 | 流量日志 | 流量日志 |
| `ac_gateway_av_log` | 网关杀毒日志 | 网关杀毒 | 告警日志 |
| `ac_malicious_url_log` | 恶意URL日志 | 恶意url | 告警日志 |
| `ac_botnet_log` | 僵尸网络日志 | 僵尸网络 | 告警日志 |
| `ac_arp_attack_log` | ARP攻击日志 | arp攻击 | 告警日志 |
| `ac_dos_attack_log` | DOS攻击日志 | dos攻击 | 告警日志 |
| `ac_channel_traffic_log` | 通道流量日志 | 通道流量日志 | 流量日志 |
| `ac_domain_traffic_log` | 域名流量日志 | 域名流量日志 | 流量日志 |
| `ac_domain_duration_log` | 域名时长日志 | 域名时长日志 | 流量日志 |
| `ac_group_traffic_log` | 组流量日志 | 组流量日志 | 流量日志 |
| `ac_protocol_traffic_log` | 协议维度流量日志 | 协议维度的流量日志 | 流量日志 |
| `ac_intrusion_log` | 被入侵日志 | 被入侵日志 | 告警日志 |
| `ac_admission_log` | 准入日志 | 准入日志 | 终端日志 |
| `ac_online_duration_log` | 上网时长日志 | 上网时长日志 | 流量日志 |
| `ac_online_user_stat_log` | 在线用户统计日志 | 在线用户统计 | 终端日志 |
| `ac_risk_terminal_log` | 风险终端日志 | 风险终端 | 告警日志 |
| `ac_shared_access_log` | 共享接入日志 | 共享接入 | 终端日志 |
| `ac_mobile_terminal_log` | 移动终端管理日志 | 移动终端管理 | 终端日志 |

## URL访问网站日志

- 原表名 / log_type 标识：`ac_url_log`
- 日志中文名：URL访问网站日志
- XLSX 工作表：URL（访问网站--域名）
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:00:01 |  |
| 常用字段 | user | string | 用户名 | wong |  |
| 常用字段 | group | string | 组名 | /部门 |  |
| 常用字段 | host_ip | string | 源ip | 10.22.58.155 |  |
| 常用字段 | dst_ip | string | 目标ip | 115.236.118.54 |  |
| 常用字段 | serv | string | 应用类型 | 访问网站 |  |
| 常用字段 | app | string | 具体应用 | 个人网站及博客 |  |
| 常用字段 | site | string | 产生日志的位置 | 5楼 |  |
| 常用字段 | tm_type | string | 终端类型 | /PC |  |
| 常用字段 | net_action | string | 访问控制，共有三种：记录 拒绝 告警 | 记录 | 共有允许、拒绝、记录三种 |
| 常用字段 | url | string | 访问的url（UTF8转码后的结果） | www.baidu.com/ |  |
| 常用字段 | DNS | string | 目标ip反查到的域名 | smtp.163.com |  |
| 常用字段 | title | string | 标题 | 百度一下，你就知道 |  |
| 常用字段 | snapshot | string | 网页快照 | /ac/aclog/actrace/20190802/137/137-0-7B5BE2C9-url/url_2348588990688.htm | 快照存储的相对路径 |
| 扩展字段 | ip_version | string | ip的类型 | IPV4 |  |
| 扩展字段 | is_webapp | int | 是否是访问网站的web应用 | 0 | 0表示非webapp 1表示webapp |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | 7f97d04a |  |
| 扩展字段 | line_no | int | 线路号 | 线路1 |  |
| 扩展字段 | serv_port | int | 目标端口 | 80 |  |
| 扩展字段 | src_port | int | 源端口 | 36874 |  |
| 扩展字段 | urllog_type | int | url日志类型 | 0 | 0：ULOG_UNKNOW,url日志未知类型<br>1：ULOG_GET_KW_FILTER,url日志关键字过滤类型<br>2：ULOG_WEBMAIL,url日志webmail类型 <br>3：ULOG_WEBMAIL_ATTACH,url日志webmail附件类型<br>4：ULOG_IMONITOR_ATTACH,url日志im monitor附件类型 |
| 扩展字段 | urltype | string | URL类型 | 搜索引擎 |  |
| 扩展字段 | urldata | string | 访问的原始的url | www.baidu.com/ |  |
| 扩展字段 | filename | string | 文件名称 | UTF-16BE_1.89KB.txt |  |
| 扩展字段 | host | string | 域名 | www.baidu.com |  |
| 扩展字段 | keyword_original | string | 搜索引擎的搜索关键字 | 如何使用微波炉 |  |
| 扩展字段 | trace_t | string | 不同日志类型的分类标识 | web_url |  |
| 扩展字段 | usr_name | string | 用户名 | haimei | 临时用户名 |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="url">auth.sangfor.com.cn</_f><br>  <_f n="DNS">auth.sangfor.com.cn</_f><br>  <_f n="title">示例标题</_f><br>  <_f n="snapshot">-</_f><br>  <_f n="urltype">搜索引擎</_f><br>  <_f n="urldata">auth.sangfor.com.cn</_f><br>  <_f n="filename">示例文件</_f><br>  <_f n="host">auth.sangfor.com.cn</_f><br>  <_f n="keyword_original">-</_f><br>  <_f n="trace_t">web_url</_f><br>  <_f n="usr_name">haimei</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：29（按 XLSX 原生表格抽取）。

## 邮件收发日志

- 原表名 / log_type 标识：`ac_mail_log`
- 日志中文名：邮件收发日志
- XLSX 工作表：mail邮件收发
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:00:01 |  |
| 常用字段 | user | string | 用户名 | wong |  |
| 常用字段 | group | string | 组名 | /部门 |  |
| 常用字段 | host_ip | string | 源ip | 10.22.58.155 |  |
| 常用字段 | dst_ip | string | 目标ip | 115.236.118.54 |  |
| 常用字段 | serv | string | 应用类型 | 邮件 |  |
| 常用字段 | app | string | 具体应用 | smtp发送邮件 |  |
| 常用字段 | site | string | 产生日志的位置 | 位置3 |  |
| 常用字段 | tm_type | string | 终端类型 | /PC |  |
| 常用字段 | net_action | string | 访问控制，共有三种：记录 拒绝 告警 | 记录 |  |
| 常用字段 | mail_title | string | 邮件标题 | 邮件标题 |  |
| 常用字段 | mail_from | string | 发送邮件的地址 | 250321160@163.com |  |
| 常用字段 | mail_to | string | 接收邮件的地址 | 542533058@qq.com |  |
| 常用字段 | mail_body | string | 邮件内容 | 今晚19:00在会议室1召开全体大会 | 邮件内容，包括邮件正文 |
| 常用字段 | mail_size | int | 邮件大小 | 10000000 | 附件大小 + 正文大小，单位：字节 |
| 扩展字段 | ip_version | string | ip的类型 | IPV4 |  |
| 扩展字段 | is_webapp | int | 是否是访问网站的web应用 | 0 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | 7b5be2c9 |  |
| 扩展字段 | line_no | int | 线路号 | 线路1 |  |
| 扩展字段 | serv_port | int | 目标端口 | 80 |  |
| 扩展字段 | src_port | int | 源端口 | 12027 |  |
| 扩展字段 | mail_status | string | 邮件状态 | 正常发送或接收 | 取值示例：<br>邮件被拒绝发送! 发信人地址在拒绝名单中<br>邮件被拒绝发送! 发信人地址在允许名单之外<br>邮件被拒绝发送! 收信人地址在拒绝名单中 <br>邮件被拒绝发送! 收信人地址在允许名单之外<br>邮件被拒绝发送! 标题或内容包含了关键字<br>邮件被拒绝发送! 包含附件类型<br>邮件被拒绝发送! 邮件附件数量大于<br>邮件被拒绝发送! 邮件大小大于 |
| 扩展字段 | trace_t | string | 不同日志类型的分类标识 | mail_send |  |
| 扩展字段 | filenamelist | string | 客户端邮件（即trace_t为mail_send或mail_recv）的附件名称列表 | Hash.exe(exe,应用程序), white.linuxso.dll(dll,其他) |  |
| 扩展字段 | filesize | int | 附件大小 | 10000 | 附件总大小 |
| 扩展字段 | attachnamelist | string | 附件名称列表 | file1.tar<br>file.exe | 所有附件名称合集的一列，只有web_mail有此数据 |
| 扩展字段 | attachpathlist | string | 附件路径列表 | /xx/xx/xx/file1.tar<br>/xx/xx/xx/file2.exe | 所有附件路径合集的一列，只有web_mail有此数据 |
| 扩展字段 | filecount | int | 附件个数 | 1 |  |
| 扩展字段 | filetype | string | 文件类型 | 压缩文件 |  |
| 扩展字段 | DNS | string | 目标ip反查到的域名 | 22.2.3.19 |  |
| 扩展字段 | nProtocol | string | 协议号 | 235 | 如 ip协议类型 11为TCP, 17为UDP |
| 扩展字段 | path | string | 附件路径 | /data/xx/xxx |  |
| 扩展字段 | account | string | 账号 | exampleaccount |  |
| 扩展字段 | tid | int | id | 1 |  |
| 扩展字段 | host | string | 域名 | oss.mail.qq.com |  |
| 扩展字段 | cc | string | 邮件的抄送地址 | zangsan@163.com |  |
| 扩展字段 | bcc | string | 邮件的密送地址 | lisi@163.com |  |
| 扩展字段 | message_id | string | 消息id | 847057943 |  |
| 扩展字段 | usr_name | string | 用户名 | 测试用户 | 临时用户名 |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="mail_title">邮件标题</_f><br>  <_f n="mail_from">250321160@163.com</_f><br>  <_f n="mail_to">542533058@qq.com</_f><br>  <_f n="mail_body">邮件正文</_f><br>  <_f n="mail_size">10000000</_f><br>  <_f n="mail_status">正常发送或接收</_f><br>  <_f n="trace_t">mail_send</_f><br>  <_f n="filenamelist">Hash.exe(exe,应用程序), white.linuxso.dll(dll,其他)</_f><br>  <_f n="filesize">10000000</_f><br>  <_f n="filecount">1</_f><br>  <_f n="filetype">压缩文件</_f><br>  <_f n="DNS">22.2.3.19</_f><br>  <_f n="nProtocol">235</_f><br>  <_f n="path">/ac/aclog/actrace/20190724/226/226-1-7B5BE2C9-mail/mail-1563965492974396-1.eml</_f><br>  <_f n="account">exampleaccount</_f><br>  <_f n="tid">1</_f><br>  <_f n="host">oss.mail.qq.com</_f><br>  <_f n="cc">examplecc</_f><br>  <_f n="cc">examplebcc</_f><br>  <_f n="message_id">847057943</_f><br>  <_f n="usr_name">测试用户</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：40（按 XLSX 原生表格抽取）。

## IM聊天日志

- 原表名 / log_type 标识：`ac_chat_log`
- 日志中文名：IM聊天日志
- XLSX 工作表：chat(聊天)
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:00:01 |  |
| 常用字段 | user | string | 用户名 | wong |  |
| 常用字段 | group | string | 组名 | /部门 |  |
| 常用字段 | host_ip | string | 源ip | 10.22.58.155 |  |
| 常用字段 | dst_ip | string | 目标ip | 115.236.118.54 |  |
| 常用字段 | serv | string | 应用类型 | IM |  |
| 常用字段 | app | string | 具体应用 | QQ |  |
| 常用字段 | site | string | 产生日志的位置 | 位置3 |  |
| 常用字段 | tm_type | string | 终端类型 | /PC |  |
| 常用字段 | net_action | string | 访问控制，共有三种：记录 拒绝 告警 | 记录 |  |
| 常用字段 | chat_from | string | 发送账号 | 2732450510 |  |
| 常用字段 | chat_to | string | 接收账号 | 25301 |  |
| 常用字段 | msg | string | 消息内容 | 示例内容1 |  |
| 扩展字段 | ip_version | string | ip的类型 | IPV4 |  |
| 扩展字段 | is_webapp | int | 是否是访问网站的web应用 | 0 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | 7f97d04a |  |
| 扩展字段 | line_no | int | 线路号 | 线路1 |  |
| 扩展字段 | nProtocol | int | 协议号 | 17 | 如 ip协议类型 11为TCP, 17为UDP |
| 扩展字段 | serv_port | int | 目标端口 | 8000 |  |
| 扩展字段 | src_port | int | 源端口 | 32403 |  |
| 扩展字段 | chataction | string | 聊天动作（接收消息 or 发送消息） | 登录QQ | 接收QQ消息，发送QQ消息，发送飞信信息，接收飞信信息"<br> GLOBAL_SENDGMSG = "发送飞信群消息"等 |
| 扩展字段 | chat_dir | string | 聊天信息的方向，是接收（in）还是发送（out） | out | 接收（in）发送（out） |
| 扩展字段 | trace_t | string | 不同日志类型的分类标识 | im_send |  |
| 扩展字段 | usr_name | string | 用户名 |  | 临时用户名 |
| 扩展字段 | mac | string | mac地址 | fe-fc-fe-3b-48-6a |  |
| 扩展字段 | DNS | string | 目标ip反查到的域名 | sz.tencent.com |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="chataction">登录QQ</_f><br>  <_f n="chat_dir">out</_f><br>  <_f n="chat_from">1648619686</_f><br>  <_f n="chat_to">1648619686</_f><br>  <_f n="msg">示例内容6</_f><br>  <_f n="trace_t">im_send</_f><br>  <_f n="usr_name">haimei</_f><br>  <_f n="mac">fe-fc-fe-3b-48-6a</_f><br>  <_f n="DNS">sz.tencent.com</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：27（按 XLSX 原生表格抽取）。

## 发帖发微博日志

- 原表名 / log_type 标识：`ac_post_log`
- 日志中文名：发帖发微博日志
- XLSX 工作表：发帖发微博
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 16:07:01 |  |
| 常用字段 | user | string | 用户名 | wong |  |
| 常用字段 | group | string | 组名 | /部门 |  |
| 常用字段 | host_ip | string | 源ip | 200.200.129.231 |  |
| 常用字段 | dst_ip | string | 目标ip | 100.100.131.252 |  |
| 常用字段 | serv | string | 应用类型 | 论坛 |  |
| 常用字段 | app | string | 具体应用 | 百度贴吧[发帖回帖] |  |
| 常用字段 | site | string | 产生日志的位置 | 位置3 |  |
| 常用字段 | tm_type | string | 终端类型 | /PC |  |
| 常用字段 | net_action | string | 访问控制，共有三种：记录 拒绝 告警 | 记录 |  |
| 常用字段 | title | string | 标题 | 最新手机开箱帖 |  |
| 常用字段 | url | string | 访问的url（UTF8转码后的结果） | tieba.baidu.com |  |
| 常用字段 | body | string | post内容 | 本文为华为新手机的开箱展示说明 |  |
| 扩展字段 | ip_version | string | ip的类型 | IPV4 |  |
| 扩展字段 | is_webapp | int | 是否是访问网站的web应用 | 0 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | 7b5be2c9 |  |
| 扩展字段 | line_no | int | 线路号 | 线路1 |  |
| 扩展字段 | serv_port | int | 目标端口 | 88 |  |
| 扩展字段 | src_port | int | 源端口 | 15 |  |
| 扩展字段 | urldata | string | 访问的原始url | tieba.baidu.com |  |
| 扩展字段 | mac | string | mac地址 | fe-fd-fe-70-95-69 |  |
| 扩展字段 | nProtocol | int | 协议号 | 17 | 如 ip协议类型 11为TCP, 17为UDP |
| 扩展字段 | host | string | 域名 | tieba.baidu.com |  |
| 扩展字段 | attachnamelist | string | 附件名称列表 | file1.tar<br>file.exe | 所有附件名称合集的一列 |
| 扩展字段 | attachpathlist | string | 附件路径列表 | /xx/xx/xx/file1.tar<br>/xx/xx/xx/file2.exe | 所有附件路径合集的一列 |
| 扩展字段 | filecount | int | 附件个数 | 1 |  |
| 扩展字段 | account | string | 账号 | 250321160 |  |
| 扩展字段 | tid | int | id（帖ID） | 1234567 | 该字段只有发帖审计才有 |
| 扩展字段 | trace_t | string | 不同日志类型的分类标识 | web_bbs |  |
| 扩展字段 | usr_name | string | 用户名 | - | 临时用户名 |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="title">aaaaa</_f><br>  <_f n="url">tieba.baidu.com</_f><br>  <_f n="urldata">tieba.baidu.com</_f><br>  <_f n="body">eeee</_f><br>  <_f n="mac">fe-fd-fe-70-95-69</_f><br>  <_f n="nProtocol">17</_f><br>  <_f n="host">tieba.baidu.com</_f><br>  <_f n="filecount">1</_f><br>  <_f n="account">250321160</_f><br>  <_f n="tid">1234567</_f><br>  <_f n="trace_t">web_bbs</_f><br>  <_f n="usr_name">-</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：31（按 XLSX 原生表格抽取）。

## 文件审计日志

- 原表名 / log_type 标识：`ac_file_audit_log`
- 日志中文名：文件审计日志
- XLSX 工作表：文件审计日志
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:09:10 |  |
| 常用字段 | user | string | 用户名 | wong |  |
| 常用字段 | group | string | 组名 | /部门 |  |
| 常用字段 | host_ip | string | 源ip | 100.100.54.199 |  |
| 常用字段 | dst_ip | string | 目标ip | 113.96.202.102 |  |
| 常用字段 | serv | string | 应用类型 | 邮件 |  |
| 常用字段 | app | string | 具体应用 | QQ邮箱[浏览] |  |
| 常用字段 | site | string | 产生日志的位置 | 位置3 |  |
| 常用字段 | tm_type | string | 终端类型 | /PC |  |
| 常用字段 | net_action | string | 访问控制，共有三种：记录 拒绝 告警 | 记录 |  |
| 常用字段 | urltype | string | URL类型 | 59693268 |  |
| 常用字段 | filename | string | 文件名称 | wp_zie_file.zip |  |
| 常用字段 | filesize | int | 文件大小 | 128 |  |
| 常用字段 | filetype | string | 文件类型 | 压缩文件 |  |
| 扩展字段 | ip_version | string | ip的类型 | IPV4 |  |
| 扩展字段 | is_webapp | int | 是否是访问网站的web应用 | 0 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | 7f97d04a |  |
| 扩展字段 | line_no | int | 线路号 | 线路1 |  |
| 扩展字段 | serv_port | int | 目标端口 | 80 |  |
| 扩展字段 | src_port | int | 源端口 | 12027 |  |
| 扩展字段 | mac | string | mac地址 | fe-fd-fe-70-95-69 |  |
| 扩展字段 | host | string | 域名 | oss.mail.qq.com |  |
| 扩展字段 | trace_t | string | 不同日志类型的分类标识 | upfile_http |  |
| 扩展字段 | usr_name | string | 用户名 | - | 临时用户名 |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="urltype">59693268</_f><br>  <_f n="filename">wp_zie_file.zip</_f><br>  <_f n="filesize">128</_f><br>  <_f n="filetype">压缩文件</_f><br>  <_f n="mac">fe-fd-fe-70-95-69</_f><br>  <_f n="host">oss.mail.qq.com</_f><br>  <_f n="trace_t">upfile_http</_f><br>  <_f n="usr_name">wwm</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：25（按 XLSX 原生表格抽取）。

## 登陆注销日志

- 原表名 / log_type 标识：`ac_login_log`
- 日志中文名：登陆注销日志
- XLSX 工作表：登陆注销
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
<12>Jun  5 11:05:07 localhost ac-online-user: [login_log][user_name:shenyang] [ip:32.1.69.102] [mac:84-65-69-39-28-de] [online_time:2026-06-05 11:05:07] [action:login] [detail:密码认证]
<12>Jun  5 11:05:16 localhost ac-online-user: [logout_log][user_name:ganjing] [ip:240b:813c:8c6:d04:758c:8ea8:49d4:b437] [mac:84-65-69-39-28-de] [offline_time:2026-06-05 11:05:16] [action:logout] [detail:用户无流量注销]
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:00:04 |  |
| 常用字段 | log_type | string | 登陆注销类型（日志记录的动作类型） | login | 共有登陆和注销两种 |
| 常用字段 | usr_name | string | 用户名 | LiHua |  |
| 常用字段 | hst_ip | string | 源ip | 100.100.17.178 |  |
| 常用字段 | login_time | string | 登陆时间 | 2019-07-23 23:59:00 |  |
| 常用字段 | online_time | string | 在线时长 | 0小时27分钟27秒 | 只有log_type为logout的时候才会有在线时长 |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | 7f97d04a |  |
| 扩展字段 | identify | string | 自定义标识，上层区分不同的日志 | 1 |  |
| 扩展字段 | record_id | int | 此条日志在dat中的序号 | 8 |  |
| 扩展字段 | auth_way | string | 认证方式 | 免认证 | 不需要认证<br>密码认证<br>短信认证<br>单点登录<br>免认证 |
| 扩展字段 | site | string | 产生日志的位置 | 位置3 |  |
| 扩展字段 | tm_type | string | 终端类型 | /PC |  |
| 扩展字段 | detail | string | 描述 | 非公用用户注销 | 注销原因，如：<br>用户过期注销<br>用户密码修改注销<br>用户绑定修改注销<br>用户无流量注销<br>认证页面注销<br>端口心跳超时注销<br>定时注销所有用户<br>MAC变动注销等 |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="log_type">login</_f><br>  <_f n="usr_name">LiHua</_f><br>  <_f n="grp_name">/</_f><br>  <_f n="auth_way">免认证</_f><br>  <_f n="hst_ip">100.100.17.178</_f><br>  <_f n="login_time">2019/7/24 0:00</_f><br>  <_f n="online_time">-</_f><br>  <_f n="site">未定义位置</_f><br>  <_f n="tm_type">/未知类型</_f><br>  <_f n="detail">非公用用户注销</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：14（按 XLSX 原生表格抽取）。

## 管理员操作日志

- 原表名 / log_type 标识：`ac_admin_op_log`
- 日志中文名：管理员操作日志
- XLSX 工作表：管理员操作日志
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 2019-07-24 10:18:00 |  |
| 常用字段 | opr_type | string | 操作类型 | 日志导出启动 |  |
| 常用字段 | user_name | string | 用户名 | admin |  |
| 常用字段 | ip_addr | string | ip地址 | 200.200.129.54 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | 0 |  |
| 扩展字段 | obj_id | string | 操作对象id | 日志导出 |  |
| 扩展字段 | depict | string | 详细信息 | admin 200.200.129.54 登录成功 |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="opr_type">登录</_f><br>  <_f n="obj_type">-</_f><br>  <_f n="user_name">admin</_f><br>  <_f n="ip_addr">200.200.129.54</_f><br>  <_f n="obj_id">控制系统登录注销</_f><br>  <_f n="depict">admin 200.200.129.54 登录成功</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：8（按 XLSX 原生表格抽取）。

## 其他行为日志

- 原表名 / log_type 标识：`ac_other_behavior_log`
- 日志中文名：其他行为日志
- XLSX 工作表：其他行为日志
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:00:13 |  |
| 常用字段 | user | string | 用户名 | 10.22.30.78 |  |
| 常用字段 | group | string | 组名 | /default/ |  |
| 常用字段 | host_ip | string | 源ip | 10.22.30.78 |  |
| 常用字段 | dst_ip | string | 目标ip | 21.21.255.255 |  |
| 常用字段 | serv | string | 应用类型 | 办公OA |  |
| 常用字段 | app | string | 具体应用 | WPS[浏览] |  |
| 常用字段 | site | string | 产生日志的位置 | 位置3 |  |
| 常用字段 | tm_type | string | 终端类型 | /PC |  |
| 常用字段 | net_action | string | 访问控制，共有三种：记录 拒绝 告警 | 记录 |  |
| 常用字段 | url | string | 访问的url（UTF8转码后的结果） | http://www.example.com |  |
| 常用字段 | DNS | string | 目标ip反查到的域名 | pool.ntp.org |  |
| 常用字段 | filename | string | 文件名称 | 示例文件 |  |
| 常用字段 | filetype | string | 文件类型 | 压缩文件 |  |
| 扩展字段 | ip_version | string | ip的类型 | IPV4 |  |
| 扩展字段 | is_webapp | int | 是否是访问网站的web应用 | 0 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | 7f97d04a |  |
| 扩展字段 | line_no | int | 线路号 | 0 |  |
| 扩展字段 | protocol | int | 协议号 | 如 ip协议类型 11为TCP, 17为UDP |  |
| 扩展字段 | serv_port | int | 目标端口 | 123 |  |
| 扩展字段 | src_port | int | 源端口 | 123 |  |
| 扩展字段 | urldata | string | 访问的原始的url | http://www.example.com:8080/ |  |
| 扩展字段 | mac | string | mac地址 | 00-0c-29-a9-1e-79 |  |
| 扩展字段 | host | string | 域名 | examplehost.com |  |
| 扩展字段 | trace_t | string | 不同日志类型的分类标识 | - |  |
| 扩展字段 | usr_name | string | 用户名 | HanMeiMei | 临时用户名 |
| 扩展字段 | detail | string | 描述 | 示例5 |  |
| 扩展字段 | policy | string | 策略 | 策略3 |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="url">-</_f><br>  <_f n="DNS">pool.ntp.org</_f><br>  <_f n="urldata">-</_f><br>  <_f n="filename">示例文件.zip</_f><br>  <_f n="filetype">压缩文件</_f><br>  <_f n="mac">00-0c-29-a9-1e-79</_f><br>  <_f n="host">-</_f><br>  <_f n="trace_t">-</_f><br>  <_f n="usr_name">HanMeiMei</_f><br>  <_f n="detail">示例5</_f><br>  <_f n="policy">策略3</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：29（按 XLSX 原生表格抽取）。

## 流量日志

- 原表名 / log_type 标识：`ac_traffic_log`
- 日志中文名：流量日志
- XLSX 工作表：流量日志
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:02:37 |  |
| 常用字段 | user | string | 用户名 | LiHua |  |
| 常用字段 | group | string | 组名 | /部门人员/ |  |
| 常用字段 | host_ip | string | 源ip | 100.100.17.8 |  |
| 常用字段 | dst_ip | string | 目标ip | :: |  |
| 常用字段 | serv | string | 应用类型 | 访问网站 |  |
| 常用字段 | app | string | 具体应用 | 软件下载 |  |
| 常用字段 | site | string | 产生日志的位置 | 位置3 |  |
| 常用字段 | tm_type | string | 终端详情 | /PC |  |
| 常用字段 | up_flux | int | 上行流量 | 4521 |  |
| 常用字段 | down_flux | int | 下行流量 | 28792 |  |
| 扩展字段 | line_no | int | 线路号 | 线路1 |  |
| 扩展字段 | ntime | int | 所在的5分钟片 | 0 | 取值范围0-287 |
| 扩展字段 | is_webapp | int | 是否是访问网站的web应用 | 0 |  |
| 扩展字段 | ip_version | string | ip的类型 | IPV4 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | 7f97d04a |  |
| 扩展字段 | usr_name | string | 用户名 | LiHua | 临时用户名 |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="usr_name">LiHua</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：18（按 XLSX 原生表格抽取）。

## 网关杀毒日志

- 原表名 / log_type 标识：`ac_gateway_av_log`
- 日志中文名：网关杀毒日志
- XLSX 工作表：网关杀毒
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:00:13 |  |
| 常用字段 | usr_name | string | 用户名 | haimei |  |
| 常用字段 | hst_ip | string | 源ip | 2.2.3.4 |  |
| 常用字段 | dst_ip | string | 目标ip | 5.5.5.5 |  |
| 常用字段 | site | string | 产生日志的位置 | 位置6 |  |
| 常用字段 | tm_type | string | 产生日志的终端类型 | /PC |  |
| 常用字段 | net_action | string | 访问控制，共有三种：记录 拒绝 告警 | 记录 |  |
| 常用字段 | url | string | 访问的url（UTF8转码后的结果） | www.baidu.com/ |  |
| 常用字段 | virus | string | 病毒名称 | bingdu.hk |  |
| 常用字段 | serv_port | int | 目标端口 | 1923 |  |
| 常用字段 | src_port | int | 源端口 | 3232 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | a89f8702 |  |
| 扩展字段 | identify | string | 自定义标识，上层区分不同的日志 | 4 |  |
| 扩展字段 | record_id | int | 此条日志在dat中的序号 | 8 |  |
| 扩展字段 | serv | string | 应用类型 | 访问网站 |  |
| 扩展字段 | app | string | 具体应用 | WPS[浏览] |  |
| 扩展字段 | date_time | string | 日志产生的时间 | 19:23:02 |  |
| 扩展字段 | virus_id | string | 病毒id | 5436345335 | 反查结果为virus字段的内容 |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="usr_name">-</_f><br>  <_f n="grp_name">-</_f><br>  <_f n="hst_ip">2.2.3.4</_f><br>  <_f n="dst_ip">5.5.5.5</_f><br>  <_f n="site">位置1</_f><br>  <_f n="tm_type">/未知类型</_f><br>  <_f n="serv">访问网站</_f><br>  <_f n="app">WPS[浏览]</_f><br>  <_f n="net_action">记录</_f><br>  <_f n="date_time">19:23:02</_f><br>  <_f n="url">www.baidu.com/</_f><br>  <_f n="virus">bingdu.hk</_f><br>  <_f n="serv_port">1923</_f><br>  <_f n="src_port">3232</_f><br>  <_f n="virus_id">5436345335</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：19（按 XLSX 原生表格抽取）。

## 恶意URL日志

- 原表名 / log_type 标识：`ac_malicious_url_log`
- 日志中文名：恶意URL日志
- XLSX 工作表：恶意url
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 20:38:54 |  |
| 常用字段 | usr_name | string | 用户名 | 3ceshi |  |
| 常用字段 | hst_ip | string | 源ip | 2.2.3.4 |  |
| 常用字段 | dst_ip | string | 目标ip | 5.5.5.5 |  |
| 常用字段 | site | string | 产生日志的位置 | 位置6 |  |
| 常用字段 | tm_type | string | 产生日志的终端类型 | /PC |  |
| 常用字段 | serv_port | int | 目标端口 | 1923 |  |
| 常用字段 | risk_level | string | 风险等级 | 3 |  |
| 常用字段 | net_action | string | 访问控制，共有三种：记录 拒绝 告警 | 记录 |  |
| 常用字段 | virus | string | 病毒名称 | bingdu.hk |  |
| 常用字段 | url | string | 访问的url（UTF8转码后的结果） | www.bingdu.com |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | b84fa602 |  |
| 扩展字段 | identify | string | 自定义标识，上层区分不同的日志 | 8 |  |
| 扩展字段 | record_id | int | 此条日志在dat中的序号 | 8 |  |
| 扩展字段 | category | string | 分类 | 1 |  |
| 扩展字段 | host | string | 域名 | 123.123.123.123 |  |
| 扩展字段 | family | string | 僵尸网络：家族 恶意链接：小类 | 123.123.123.123 |  |
| 扩展字段 | nProtocol | string | 协议号 | 8 | 如 ip协议类型 11为TCP, 17为UDP |
| 扩展字段 | src_port | int | 源端口 | 3232 |  |
| 扩展字段 | packet | string | 数据包 | 2.pcap |  |
| 扩展字段 | ioc_id | string | 热点事件的key | 1 |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="usr_name">3ceshi</_f><br>  <_f n="grp_name">/</_f><br>  <_f n="hst_ip">2.2.3.4</_f><br>  <_f n="dst_ip">5.5.5.5</_f><br>  <_f n="site">未定义位置</_f><br>  <_f n="tm_type">-</_f><br>  <_f n="serv_port">1923</_f><br>  <_f n="risk_level">3</_f><br>  <_f n="net_action">记录</_f><br>  <_f n="virus">bingdu.hk</_f><br>  <_f n="url">www.bingdu.com</_f><br>  <_f n="category">1</_f><br>  <_f n="host">123.123.123.123</_f><br>  <_f n="family">123.123.123.123</_f><br>  <_f n="nProtocol">FTP</_f><br>  <_f n="src_port">3232</_f><br>  <_f n="packet">2.pcap</_f><br>  <_f n="ioc_id">1</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：22（按 XLSX 原生表格抽取）。

## 僵尸网络日志

- 原表名 / log_type 标识：`ac_botnet_log`
- 日志中文名：僵尸网络日志
- XLSX 工作表：僵尸网络
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 20:38:54 |  |
| 常用字段 | usr_name | string | 用户名 | 3ceshi |  |
| 常用字段 | hst_ip | string | 源ip | 2.2.3.4 |  |
| 常用字段 | dst_ip | string | 目标ip | 5.5.5.5 |  |
| 常用字段 | site | string | 产生日志的位置 | 位置6 |  |
| 常用字段 | tm_type | string | 产生日志的终端类型 | /PC |  |
| 常用字段 | serv_port | int | 目标端口 | 1923 |  |
| 常用字段 | risk_level | string | 风险等级 | 3 |  |
| 常用字段 | net_action | string | 访问控制，共有三种：记录 拒绝 告警 | 消息内容 |  |
| 常用字段 | virus | string | 病毒名称 | bingdu.hk |  |
| 常用字段 | url | string | 访问的url（UTF8转码后的结果） | www.bingdu.com |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | b84fa602 |  |
| 扩展字段 | identify | string | 自定义标识，上层区分不同的日志 | 9 |  |
| 扩展字段 | record_id | int | 此条日志在dat中的序号 | 8 |  |
| 扩展字段 | category | string | 分类 |  |  |
| 扩展字段 | host | string | 域名 | 123.123.123.123 |  |
| 扩展字段 | family | string | 僵尸网络：家族 恶意链接：小类 |  |  |
| 扩展字段 | nProtocol | string | 协议号 | 8 | 如 ip协议类型 11为TCP, 17为UDP |
| 扩展字段 | src_port | int | 源端口 | 3232 |  |
| 扩展字段 | packet | string | 数据包 |  |  |
| 扩展字段 | ioc_id | string | 热点事件的key |  |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="usr_name">3ceshi</_f><br>  <_f n="grp_name">/</_f><br>  <_f n="hst_ip">2.2.3.4</_f><br>  <_f n="dst_ip">5.5.5.5</_f><br>  <_f n="site">未定义位置</_f><br>  <_f n="tm_type">-</_f><br>  <_f n="serv_port">1923</_f><br>  <_f n="risk_level">3</_f><br>  <_f n="net_action">记录</_f><br>  <_f n="virus">bingdu.hk</_f><br>  <_f n="url">www.bingdu.com</_f><br>  <_f n="category">1</_f><br>  <_f n="host">123.123.123.123</_f><br>  <_f n="family">123.123.123.123</_f><br>  <_f n="nProtocol">FTP</_f><br>  <_f n="src_port">3232</_f><br>  <_f n="packet">2.pcap</_f><br>  <_f n="ioc_id">1</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：22（按 XLSX 原生表格抽取）。

## ARP攻击日志

- 原表名 / log_type 标识：`ac_arp_attack_log`
- 日志中文名：ARP攻击日志
- XLSX 工作表：arp攻击
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 18:52:45 |  |
| 常用字段 | usr_name | string | 用户名 | LiHua |  |
| 常用字段 | site | string | 产生日志的位置 | 位置3 |  |
| 常用字段 | tm_type | string | 产生日志的终端类型 | /PC |  |
| 常用字段 | hst_ip | string | 源ip | 172.16.207.10 |  |
| 常用字段 | dst_ip | string | 目标ip | 172.16.207.249 |  |
| 常用字段 | risk_level | string | 风险等级 | 3 |  |
| 常用字段 | serv_port | int | 目标端口 | 8000 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | 7f97d04a |  |
| 扩展字段 | identify | string | 自定义标识，上层区分不同的日志 | 10 |  |
| 扩展字段 | record_id | int | 此条日志在dat中的序号 | 8 |  |
| 扩展字段 | sigclass | string | 防御类型 | ARP攻击 |  |
| 扩展字段 | signame | string | 描述 | 无效的ARP回应，源MAC地址: fe:fc:fe:13:69:32 |  |
| 扩展字段 | src_port | int | 源端口 | 32403 |  |
| 扩展字段 | app | string | 具体应用 | QQ |  |
| 扩展字段 | flags | int | TCP标志，其它协议不用 | 0 |  |
| 扩展字段 | net_action | string | 访问控制，共有三种：记录 拒绝 告警 | 拒绝 |  |
| 扩展字段 | nProtocol | string | 协议号 | 15 | 如 ip协议类型 11为TCP, 17为UDP |
| 扩展字段 | ref | string | 引用链接 | www.example.com |  |
| 扩展字段 | sid | string | 规则编号 | 1 |  |
| 扩展字段 | tv_sec | int | 事件发生的秒数 | 0 |  |
| 扩展字段 | tv_usec | int | 事件发生时的微秒数 | 10 |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="usr_name">LiHua</_f><br>  <_f n="site">未定义位置</_f><br>  <_f n="tm_type">/PC</_f><br>  <_f n="hst_ip">172.16.207.10</_f><br>  <_f n="dst_ip">172.16.207.249</_f><br>  <_f n="risk_level">3</_f><br>  <_f n="sigclass">ARP攻击</_f><br>  <_f n="signame">无效的ARP回应，源MAC地址: fe:fc:fe:13:69:32</_f><br>  <_f n="serv_port">8000</_f><br>  <_f n="src_port">32403</_f><br>  <_f n="app">QQ</_f><br>  <_f n="flags">0</_f><br>  <_f n="net_action">拒绝</_f><br>  <_f n="nProtocol">15</_f><br>  <_f n="ref">www.example.com</_f><br>  <_f n="sid">1</_f><br>  <_f n="tv_sec">0</_f><br>  <_f n="tv_usec">10</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：23（按 XLSX 原生表格抽取）。

## DOS攻击日志

- 原表名 / log_type 标识：`ac_dos_attack_log`
- 日志中文名：DOS攻击日志
- XLSX 工作表：dos攻击
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:02:42 |  |
| 常用字段 | usr_name | string | 用户名 | LiHua |  |
| 常用字段 | site | string | 产生日志的位置 | 位置4 |  |
| 常用字段 | tm_type | string | 产生日志的终端类型 | /PC |  |
| 常用字段 | hst_ip | string | 源ip | fe80::ed01:e304:afb2:e624 |  |
| 常用字段 | dst_ip | string | 目标ip | ff02::1:3 |  |
| 常用字段 | risk_level | string | 风险等级 | 1 |  |
| 常用字段 | serv_port | int | 目标端口 | 5355 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | a89f8702 |  |
| 扩展字段 | identify | string | 自定义标识，上层区分不同的日志 | 11 |  |
| 扩展字段 | record_id | int | 此条日志在dat中的序号 | 8 |  |
| 扩展字段 | sigclass | string | 防御类型 | UDP flood |  |
| 扩展字段 | signame | string | 描述 | (eth0, > 1000 req/sec): (FE:FC:FE:01:AB:68) |  |
| 扩展字段 | src_port | int | 源端口 | 56993 |  |
| 扩展字段 | app | string | 具体应用 | QQ |  |
| 扩展字段 | flags | int | TCP标志，其它协议不用 | 0 |  |
| 扩展字段 | net_action | string | 访问控制，共有三种：记录 拒绝 告警 | 拒绝 |  |
| 扩展字段 | nProtocol | string | 协议号 | 17 | 如 ip协议类型 11为TCP, 17为UDP |
| 扩展字段 | ref | string | 引用链接 | www.example.com |  |
| 扩展字段 | sid | string | 规则编号 | 1 |  |
| 扩展字段 | tv_sec | int | 事件发生的秒数 | 0 |  |
| 扩展字段 | tv_usec | int | 事件发生时的微秒数 | 10 |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="usr_name">-</_f><br>  <_f n="grp_name">-</_f><br>  <_f n="site">未定义位置</_f><br>  <_f n="tm_type">/PC</_f><br>  <_f n="hst_ip">fe80::ed01:e304:afb2:e624</_f><br>  <_f n="dst_ip">ff02::1:3</_f><br>  <_f n="risk_level">1</_f><br>  <_f n="sigclass">UDP flood</_f><br>  <_f n="signame">(eth0, &gt; 1000 req/sec): (FE:FC:FE:01:AB:68)</_f><br>  <_f n="serv_port">5355</_f><br>  <_f n="src_port">56993</_f><br>  <_f n="app">QQ</_f><br>  <_f n="flags">0</_f><br>  <_f n="net_action">1</_f><br>  <_f n="nProtocol">17</_f><br>  <_f n="ref">www.example.com</_f><br>  <_f n="sid">1</_f><br>  <_f n="tv_sec">0</_f><br>  <_f n="tv_usec">10</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：23（按 XLSX 原生表格抽取）。

## 通道流量日志

- 原表名 / log_type 标识：`ac_channel_traffic_log`
- 日志中文名：通道流量日志
- XLSX 工作表：通道流量日志
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:27:58 |  |
| 常用字段 | active_user | int | 活跃用户数 | 60 |  |
| 常用字段 | channel_path | string | 所属通道 | /时延敏感型应用保障/ |  |
| 常用字段 | up_flux | int | 上行流量 | 3269996 |  |
| 常用字段 | down_flux | int | 下行流量 | 7303783 |  |
| 常用字段 | total_user | int | 总用户数 | 106 |  |
| 扩展字段 | line_no | int | 线路号 | 线路1 |  |
| 扩展字段 | ip_version | string | ip的类型 | ipv4 |  |
| 扩展字段 | ntime | int | 所在的5分钟片 | 5 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | 7f97d04a |  |
| 扩展字段 | record_id | int | 此条日志在dat中的序号 | 8 |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 |  | 此日志没有result字段 |

> 字段行数：12（按 XLSX 原生表格抽取）。

## 域名流量日志

- 原表名 / log_type 标识：`ac_domain_traffic_log`
- 日志中文名：域名流量日志
- XLSX 工作表：域名流量日志
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:00:12 |  |
| 常用字段 | user | string | 用户名 | HanMeiMei |  |
| 常用字段 | group | string | 组名 | /部门人员/ |  |
| 常用字段 | host_ip | string | 源ip | 10.21.2.35 |  |
| 常用字段 | dst_ip | string | 目标ip | 27.102.107.137 |  |
| 常用字段 | serv | string | 应用类型 | 访问网站 |  |
| 常用字段 | app | string | 具体应用 | 其他企业网站 |  |
| 常用字段 | up_flux | int | 上行流量 | 254 |  |
| 常用字段 | down_flux | int | 下行流量 | 443 |  |
| 常用字段 | site | string | 产生日志的位置 | 位置4 |  |
| 常用字段 | tm_type | string | 终端详情 | /PC |  |
| 扩展字段 | line_no | int | 线路号 | 线路1 |  |
| 扩展字段 | ntime | int | 所在的5分钟片 | 0 |  |
| 扩展字段 | ip_version | string | ip的类型 | IPV4 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | 7f97d04a |  |
| 扩展字段 | record_id | int | 此条日志在dat中的序号 | 8 |  |
| 扩展字段 | usr_name | string | 用户名 | HanMeiMei | 临时用户名 |
| 扩展字段 | host | string | 域名 | update.bddp.net |  |
| 扩展字段 | mac | string | mac地址 | 00-0c-29-97-b6-f0 |  |
| 扩展字段 | nSvcPort | string | 目的端口 | 80 |  |
| 扩展字段 | nSrcPort | string | 源端口 | 52279 |  |
| 扩展字段 | nProtocol | string | 协议号 | 6 | 如 ip协议类型 11为TCP, 17为UDP |
| 扩展字段 | termtype | string | 终端详情 | PC(Windows PC) |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="usr_name">10.21.3.68</_f><br>  <_f n="host">config.i.duba.net</_f><br>  <_f n="mac">00-90-0b-44-82-49</_f><br>  <_f n="nSvcPort">80</_f><br>  <_f n="nSrcPort">62266</_f><br>  <_f n="nProtocol">6</_f><br>  <_f n="termtype">PC(Windows PC)</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：24（按 XLSX 原生表格抽取）。

## 域名时长日志

- 原表名 / log_type 标识：`ac_domain_duration_log`
- 日志中文名：域名时长日志
- XLSX 工作表：域名时长日志
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:00:21 |  |
| 常用字段 | user | string | 用户名 | HanMeiMei |  |
| 常用字段 | group | string | 组名 | /部门人员/ |  |
| 常用字段 | host_ip | string | 源ip | 100.100.54.98 |  |
| 常用字段 | serv | string | 应用类型 | 访问网站 |  |
| 常用字段 | app | string | 具体应用 | 搜索引擎 |  |
| 常用字段 | site | string | 产生日志的位置 | 位置4 |  |
| 常用字段 | tm_type | string | 终端详情 | /PC |  |
| 常用字段 | seconds | int | 时长(单位:秒) | 21 |  |
| 扩展字段 | ntime | int | 所在的5分钟片 | 1 |  |
| 扩展字段 | ip_version | string | ip的类型 | IPV4 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | 7f97d04a |  |
| 扩展字段 | record_id | int | 此条日志在dat中的序号 | 8 |  |
| 扩展字段 | usr_name | string | 用户名 | HanMeiMei | 临时用户名 |
| 扩展字段 | host | string | 域名 | www.baidu.com |  |
| 扩展字段 | mac | string | mac地址 | fe-fc-fe-5a-6e-03 |  |
| 扩展字段 | nSvcPort | string | 目的端口 | 80 |  |
| 扩展字段 | nSrcPort | string | 源端口 | 36872 |  |
| 扩展字段 | nProtocol | string | 协议号 | 6 | 如 ip协议类型 11为TCP, 17为UDP |
| 扩展字段 | termtype | string | 终端详情 | /PC |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="usr_name">wwm</_f><br>  <_f n="host">www.baidu.com</_f><br>  <_f n="mac">fe-fc-fe-5a-6e-03</_f><br>  <_f n="nSvcPort">80</_f><br>  <_f n="nSrcPort">36872</_f><br>  <_f n="nProtocol">6</_f><br>  <_f n="termtype">未知类型</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：21（按 XLSX 原生表格抽取）。

## 组流量日志

- 原表名 / log_type 标识：`ac_group_traffic_log`
- 日志中文名：组流量日志
- XLSX 工作表：组流量日志
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:02:37 |  |
| 常用字段 | group | string | 组名 | /部门人员/ |  |
| 常用字段 | serv | string | 应用类型 | 网络协议 |  |
| 常用字段 | app | string | 具体应用 | HTTP-HTTP2.0 |  |
| 常用字段 | up_flux | int | 上行流量 | 2587 |  |
| 常用字段 | down_flux | int | 下行流量 | 1632 |  |
| 常用字段 | site | string | 产生日志的位置 | 位置4 |  |
| 常用字段 | tm_type | string | 产生日志的终端类型 | /PC |  |
| 扩展字段 | line_no | int | 线路号 | 线路1 |  |
| 扩展字段 | ntime | int | 所在的5分钟片 | 0 |  |
| 扩展字段 | ip_version | string | ip的类型 | IPV6 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | 7f97d04a |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | - | 此日志没有result字段 |

> 字段行数：13（按 XLSX 原生表格抽取）。

## 协议维度流量日志

- 原表名 / log_type 标识：`ac_protocol_traffic_log`
- 日志中文名：协议维度流量日志
- XLSX 工作表：协议维度的流量日志
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:02:37 |  |
| 常用字段 | user | string | 用户名 | zhangsan |  |
| 常用字段 | group | string | 组名 | /部门集群用户组/ |  |
| 常用字段 | host_ip | string | 源ip | 10.22.59.140 |  |
| 常用字段 | dst_ip | string | 目标ip | :: |  |
| 常用字段 | serv | string | 应用类型 | 访问网站 |  |
| 常用字段 | app | string | 具体应用 | IT相关 |  |
| 常用字段 | http_type | string | 协议类型 | HTTPS |  |
| 常用字段 | site | string | 产生日志的位置 | 位置4 |  |
| 常用字段 | tm_type | string | 产生日志的终端类型 | /PC |  |
| 常用字段 | up_flux | int | 上行流量 | 4780 |  |
| 常用字段 | down_flux | int | 下行流量 | 9963 |  |
| 扩展字段 | line_no | int | 线路号 | 线路1 |  |
| 扩展字段 | ntime | int | 所在的5分钟片 | 0 |  |
| 扩展字段 | ip_version | string | ip的类型 | IPV4 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | 7f97d04a |  |
| 扩展字段 | usr_name | string | 用户名 | zhangsan | 临时用户名 |
| 扩展字段 | file_type | string | 文件类型 | 文本 |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="usr_name">zhangsan</_f><br>  <_f n="file_type">115489864</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：19（按 XLSX 原生表格抽取）。

## 被入侵日志

- 原表名 / log_type 标识：`ac_intrusion_log`
- 日志中文名：被入侵日志
- XLSX 工作表：被入侵日志
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 10:07:35 |  |
| 常用字段 | host_ip | string | 源ip | 100.151.247.33 |  |
| 常用字段 | dst_ip | string | 目标ip | 22.1.226.197 |  |
| 常用字段 | pri | string | （安全）优先级（高，中，低） | 1 |  |
| 常用字段 | sid | string | 规则编号 | 1 |  |
| 常用字段 | site | string | 产生日志的位置 | 示例位置1 |  |
| 常用字段 | tm_type | string | 产生日志的终端类型 | /PC |  |
| 常用字段 | src_port | int | 源端口 | 23 |  |
| 常用字段 | serv_port | int | 目标端口 | 232 |  |
| 常用字段 | net_action | string | 访问控制，共有三种：记录 拒绝 告警 | 记录 |  |
| 常用字段 | flags | int | TCP标志，其它协议不用 | 0 |  |
| 常用字段 | ref | string | 引用链接 |  |  |
| 常用字段 | sigclass | string | 防御类型 | 入侵类型 |  |
| 常用字段 | signame | string | 描述 | 告警信息 |  |
| 扩展字段 | tv_sec | int | 事件发生的秒数 | 134 |  |
| 扩展字段 | tv_usec | int | 事件发生时的微秒数 | 0 |  |
| 扩展字段 | protocol | int | 协议号 | 6 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | a89f8702 |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="ref">提供规则说明url</_f><br>  <_f n="sigclass">入侵类型</_f><br>  <_f n="signame">告警信息</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：19（按 XLSX 原生表格抽取）。

## 准入日志

- 原表名 / log_type 标识：`ac_admission_log`
- 日志中文名：准入日志
- XLSX 工作表：准入日志
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 10:01:35 |  |
| 常用字段 | user | string | 用户名 | zhangsan |  |
| 常用字段 | group | string | 组名 | /部门集群用户组/ |  |
| 常用字段 | host_ip | string | 源ip | 2.3.5.2 |  |
| 常用字段 | site | string | 产生日志的位置 | 位置1 |  |
| 常用字段 | tm_type | string | 产生日志的终端类型 | /PC |  |
| 常用字段 | rule_type | string | 违规类型 | 1 |  |
| 常用字段 | action | string | 对此条日志的违规操作 | 禁止上网 | 一共有八种： 禁止上网 停止进程 启动进程 禁用设备 删除文件 删除注册表项 添加注册表项 只记录 |
| 常用字段 | rule_name | string | 规则名称 | 非法操作 |  |
| 常用字段 | content | string | 违规描述 | 不能运行chrome.exe! |  |
| 扩展字段 | ip_version | string | ip的类型 | IPV4 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | a89f8702 |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="rule_name">非法操作</_f><br>  <_f n="content">不能运行chrome.exe!</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：13（按 XLSX 原生表格抽取）。

## 上网时长日志

- 原表名 / log_type 标识：`ac_online_duration_log`
- 日志中文名：上网时长日志
- XLSX 工作表：上网时长日志
- 日志类别（业务初判）：流量日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:02:37 |  |
| 常用字段 | user | string | 用户名 | zhangxue |  |
| 常用字段 | group | string | 组名 | /部门集群用户组/ |  |
| 常用字段 | host_ip | string | 源ip | 172.16.207.225 |  |
| 常用字段 | serv | string | 应用类型 | 网络存储 |  |
| 常用字段 | app | string | 具体应用 | 百度网盘[浏览] |  |
| 常用字段 | site | string | 产生日志的位置 | 位置1 |  |
| 常用字段 | tm_type | string | 产生日志的终端类型 | /PC |  |
| 常用字段 | seconds | int | 时长(单位:秒) | 67 |  |
| 扩展字段 | ntime | int | 所在的5分钟片 | 0 |  |
| 扩展字段 | line_no | int | 线路号 | 线路1 |  |
| 扩展字段 | is_webapp | int | 是否是访问网站的web应用 | 0 |  |
| 扩展字段 | ip_version | string | ip的类型 | IPV4 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | 7f97d04a |  |
| 扩展字段 | usr_name | string | 用户名 | zhangxue | 临时用户名 |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="usr_name">zhangxue</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：16（按 XLSX 原生表格抽取）。

## 在线用户统计日志

- 原表名 / log_type 标识：`ac_online_user_stat_log`
- 日志中文名：在线用户统计日志
- XLSX 工作表：在线用户统计
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:05:01 |  |
| 常用字段 | usr_count | int | 在线用户数 | 27 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | f6dd9f69 |  |
| 扩展字段 | identify | string | 自定义标识，上层区分不同的日志 | 2 |  |
| 扩展字段 | record_id | int | 此条日志在dat中的序号 | 8 |  |
| 扩展字段 | ntime | int | 所在的5分钟片 | 1 |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="grp_name">/</_f><br>  <_f n="ntime">1</_f><br>  <_f n="usr_count">0</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：7（按 XLSX 原生表格抽取）。

## 风险终端日志

- 原表名 / log_type 标识：`ac_risk_terminal_log`
- 日志中文名：风险终端日志
- XLSX 工作表：风险终端
- 日志类别（业务初判）：告警日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 08:37:00 |  |
| 常用字段 | usr_name | string | 用户名 | haimei |  |
| 常用字段 | dst_ip | string | 目标ip | 5.5.5.5 |  |
| 常用字段 | hst_ip | string | 源ip | 2.2.3.4 |  |
| 常用字段 | net_action | string | 访问控制，共有三种：记录 拒绝 告警 | 记录 |  |
| 常用字段 | risk_type | string | 风险类别 | 1 |  |
| 常用字段 | risk_name | string | 风险名称 |  |  |
| 常用字段 | risk_level | string | 风险等级 | 2 | 1为最高 |
| 常用字段 | date_time | string | 日志产生的时间 | 19:00:21 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | a89f8702 |  |
| 扩展字段 | identify | string | 自定义标识，上层区分不同的日志 | 3 |  |
| 扩展字段 | record_id | int | 此条日志在dat中的序号 | 8 |  |
| 扩展字段 | site | string | 产生日志的位置 | 位置1 |  |
| 扩展字段 | tm_type | string | 产生日志的终端类型 | /PC |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="usr_name">-</_f><br>  <_f n="grp_name">-</_f><br>  <_f n="dst_ip">5.5.5.5</_f><br>  <_f n="hst_ip">2.2.3.4</_f><br>  <_f n="site">未定义位置</_f><br>  <_f n="tm_type">/PC</_f><br>  <_f n="net_action">记录</_f><br>  <_f n="risk_type">1</_f><br>  <_f n="risk_name">5767887878</_f><br>  <_f n="risk_level">2</_f><br>  <_f n="date_time">19:00:21</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：15（按 XLSX 原生表格抽取）。

## 共享接入日志

- 原表名 / log_type 标识：`ac_shared_access_log`
- 日志中文名：共享接入日志
- XLSX 工作表：共享接入
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:02:42 |  |
| 常用字段 | usr_name | string | 用户名 | LiHua |  |
| 常用字段 | net_action | string | 访问控制，共有三种：记录 拒绝 告警 | 记录 |  |
| 常用字段 | hst_ip | string | 源ip | 2.2.3.4 |  |
| 常用字段 | dst_ip | string | 目标ip | 5.5.5.5 |  |
| 常用字段 | site | string | 产生日志的位置 | 位置3 |  |
| 常用字段 | tm_type | string | 产生日志的终端类型 | /PC |  |
| 常用字段 | detail | string | 描述 | 多终端 |  |
| 常用字段 | prcnt | int | 共享的终端个数 | 3 |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | a89f8702 |  |
| 扩展字段 | identify | string | 自定义标识，上层区分不同的日志 | 5 |  |
| 扩展字段 | record_id | int | 此条日志在dat中的序号 | 8 |  |
| 扩展字段 | date_time | string | 日志产生的时间 | 19:23:02 |  |
| 扩展字段 | policy | string | 策略 | 策略5 |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="usr_name">-</_f><br>  <_f n="grp_name">-</_f><br>  <_f n="net_action">记录</_f><br>  <_f n="hst_ip">2.2.3.4</_f><br>  <_f n="dst_ip">5.5.5.5</_f><br>  <_f n="site">未定义位置</_f><br>  <_f n="tm_type">/PC</_f><br>  <_f n="detail">多终端</_f><br>  <_f n="date_time">19:23:02</_f><br>  <_f n="policy">aaa</_f><br>  <_f n="prcnt">3</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：15（按 XLSX 原生表格抽取）。

## 移动终端管理日志

- 原表名 / log_type 标识：`ac_mobile_terminal_log`
- 日志中文名：移动终端管理日志
- XLSX 工作表：移动终端管理
- 日志类别（业务初判）：终端日志

### 原始日志样例

```text
（源 XLSX 未提供该表独立 syslog 样例；字段举例见下表。）
```

### 源字段定义

> 列与源 XLSX 一致：`字段分组` / `字段` / `字段类型` / `字段说明` / `字段举例` / `备注`

| 字段分组 | 字段 | 字段类型 | 字段说明 | 字段举例 | 备注 |
| --- | --- | --- | --- | --- | --- |
| 常用字段 | record_time | string | 产生日志的时间 | 00:02:42 |  |
| 常用字段 | usr_name | string | 用户名 | LiHua |  |
| 常用字段 | hst_ip | string | 源ip | 2.2.3.4 |  |
| 常用字段 | site | string | 产生日志的位置 | 位置3 |  |
| 常用字段 | tm_type | string | 产生日志的终端类型 | /PC |  |
| 常用字段 | freeze | int | 状态 | on | 冻结状态 |
| 常用字段 | detail | sstring | 描述 | test |  |
| 扩展字段 | dev_id | int | 设备id，区分不同的设备 | a89f8702 |  |
| 扩展字段 | identify | string | 自定义标识，上层区分不同的日志 | 6 |  |
| 扩展字段 | record_id | int | 此条日志在dat中的序号 | 8 |  |
| 扩展字段 | net_action | string | 访问控制，共有三种：记录 拒绝 告警 | 记录 |  |
| 扩展字段 | result | string | 所有私有字段拼接成的xml格式的字符串 | <?xml version="1.0" encoding="utf-8"?><br><_d><br>  <_f n="usr_name">-</_f><br>  <_f n="grp_name">-</_f><br>  <_f n="hst_ip">2.2.3.4</_f><br>  <_f n="site">未定义位置</_f><br>  <_f n="tm_type">587815317</_f><br>  <_f n="freeze">on</_f><br>  <_f n="detail">test</_f><br>  <_f n="net_action">记录</_f><br></_d> | result字段是由所有私有字段拼接而成，长度较长，设计该字段，是出于便于扩展的考虑。所以，如果常用字段和扩展字段的信息能满足需求，不建议勾选result字段，以减少导出的csv文件大小，并减少syslog日志超长而被截断的可能性。 |

> 字段行数：12（按 XLSX 原生表格抽取）。
