# 深信服 SIP/EDR Syslog 日志说明

来源文档：`1-doc/77版本sangfor-SIP-syslog格式说明.docx`。API 文档作为接口背景资料保留在源目录；本文件以 Syslog 格式说明为字段和样例主来源。

## 拟生成日志类型清单

| 原始日志章节 | 日志类别 | 说明 |
| --- | --- | --- |
| 1.安全事件日志 | 安全事件日志 | SIP/EDR 安全事件 |
| 2.安全告警日志 | 告警日志 | SIP/EDR 安全告警 |

## 1.安全事件日志

### 源字段定义

| 字段名 | 字段类型 | 字段含义 | 字段规则 |
| --- | --- | --- | --- |
| log_time | int | 日志时间 | 1540142475 |
| threat_level | int | 确定性等级 | 见 1.2章节说明 |
| suspect_level | int | 威胁等级 | 见 1.2章节说明 |
| ip | string | 资产IP | 发生了对应安全事件的内网IP地址，如1.1.1.1 |
| asset_id | int | 资产id |  |
| src_ip | string | 源IP/控制者IP/攻击者IP | 当ip作为源时产生安全事件，比如内网ip中毒后，对内网其他主机进行攻击，那么检测到的安全事件是该ip作为源；此时src_ip 等于ip，dst_ip为空或者0.0.0.0；用于判断安全事件产生的方向 |
| dst_ip | string | 目标IP | 当ip作为目的时产生的安全事件。比如内网的ip被互联网黑客控制的过程，那么检测到的安全事件是该ip作为目的；此时dst_ip 等于ip,src_ip为空或者0.0.0.0；用于判断安全事件产生的方向 |
| event_evidence | string | 事件举证 |  |
| event_content | string | 事件描述 |  |
| solution | string | 处置建议/漏洞修补方案 |  |
| eventKey | string | 用于查找日志 | Eg:”coengine\|104008” |
| branchId | string | 分支id |  |
| principle | string | 原理 |  |
| tag | list | 标签 |  |
| classify1_id | int | 资产一级分类 | 1: 服务器2: 终端....具体查看1.4 classfy对应关系 |
| classify_id | int | 资产分类 | 10000: 服务器20000: 终端50000: 互联网....具体查看1.4 classfy对应关系 |
| recordDate | int | 事件产生的日期(非时间戳) | Eg. 20170701 |
| detectEngine | string | 检测 引擎的名字 |  |
| ruleId | string | 规则id(用来找到对应举证信息格式) |  |
| firstTime | int | 安全事件产生的时间戳 | Eg. 1494582328 |
| msg_type | int | 事件大类 | 见1.3 中分类说明 |
| msg_sub_type | int | 事件小类 |  |
| sub_attack_type | int | 攻击子类 |  |
| module_name | string | 事件大类名称 |  |
| sub_attack_name | string | 事件小类名称 |  |
| sub_attack_type_name | string | 攻击子类名称 |  |
| stage | Int | 攻击阶段 | 1=>脆弱性风险2=>侦察入侵3=>入侵4=>命令控制5=>横向控制6=>目标达成黑产牟利/挖矿/中病毒/数据窃取，这些都归到目标达成里面 |
| hostRisk | string | 风险主机(ip+branchName) | Eg. ‘1.1.1.1(业务1)’ |
| dealStatus | int | 处理状态 | 0：未处理 1：已处理 |
| hostName | string | 用户名/主机名 | 依据事件所属终端，获取终端的hostName |
| eventType | int | 是否为热点事件 | 0：不是 1：是 |
| branch_name | string | 分支名称 |  |
| emergency | string | 紧急程度 | "info": "信息","normal": "一般","important": "重要","emergent": "紧急" |
| count | int | 攻击次数 | 100 |
| role | int | 攻击角色 | 1攻击2，遭受 |
| brief | string | 告警简短描述 |  |
| attack_state | int | 攻击结果 | 攻击结果：3=>失陷 2=>成功 1=>失败 0=>待研判 |

### 1.3 范例

```text
发送syslog的格式为 ：(facility = user-level messages，日志级别为：info)
发送时间 客户端IP 日志类型 日志
2021-07-08 10:18:00|!secevent|!10.60.61.233|!{"dealStatus": "", "firstTime": 1625553809, "msg_type": "209", "scan_time": "", "ip": "1.1.1.1", "tampered_url": "", "hostRisk": "1.1.1.1(Asset1)", "eventKey": "117830036", "attack_state": 0, "brief": "主机访问了Petya勒索病毒通信域名", "password_autofill": "", "tag": ["Petya", "勒索病毒"], "detectEngine": "安全日志分析引擎", "threat_level": 3, "dst_mac_addr": "", "sub_attack_name": "勒索", "asset_id": 5, "vulnerability_description": "", "scan_success": "", "src_port": "", "emergency": "emergent", "sub_attack_type_name": "", "branchId": "17", "src_mac_addr": "", "directory_browsing": "", "sub_attack_type": "0", "domain_name": "", "rsp_email": "", "src_ip": "0.0.0.0", "event_evidence": "", "role": 2, "attachment": "", "eventType": 1, "recordDate": 20210706, "classify_id": "", "hostName": "", "phishing_link": "", "ruleId": "117830036", "attack_time": "", "attack_count": "", "suspect_level": 2, "branch_name": "Asset1", "msg_sub_type": "4", "downstream_traffic": "", "data_collection_size": "", "dst_ip": "1.1.1.1", "log_time": 1625553809, "principle": "Petya勒索病毒釆用（CVE-2017-0199) RTF漏洞进行钓鱼攻击，通过EternalBlue（永恒之蓝）和EternalRomance（永恒浪漫）漏洞横向传播，用户一旦感染，病毒会修改系统的MBR引导扇区，当电脑重启时，病毒代码会在Windows操作系统之前接管电脑，执行加密等恶意操作。当加密完成后，病毒要求受害者支付价值300美元的比特币之后，才会回复解密密钥。", "upstream_traffic": "", "vulnerability_name": "", "stage": 4, "count": 2, "msg_count": "", "server_sensative_directory": "", "session_token": "", "url": "", "scan_count": "", "event_content": "主机访问了Petya勒索病毒通信域名", "solution": "1、确认该主机是否为DNS服务器或域控服务器（DNS代理），如果是请将该主机IP添加到失陷主机白名单即可；2、推荐使用深信服EDR专杀工具进行病毒查杀：<a href=\"http://edr.sangfor.com.cn/tool/SfabAntiBot.zip\" target=\"_blank\">http://edr.sangfor.com.cn/tool/SfabAntiBot.zip</a>3、如以上推荐工具查杀不出来，可使用第三方杀毒工具进行查杀；加固建议：1、下载安装补丁：<a href=\"https://docs.microsoft.com/zh-cn/security-updates/securitybulletins/2017/ms17-010\" target=\"_blank\">https://docs.microsoft.com/zh-cn/security-updates/securitybulletins/2017/ms17-010</a>日常维护：1、如无业务需要，建议关闭文件共享端口（139、445）；2、及时更新系统补丁，可以使用windows自动更新或采用腾讯管家等进行更新；3、对重要数据进行定期非本地备份；", "email_from": "", "email_to": "", "dst_host": "", "dst_port": "", "module_name": "感染恶意文件", "classify1_id": "", "multi_deal_status": 0, "data_collection_time": "", "src_host": ""}
```

### 1.4 数据json格式

```text
{
"dealStatus": "",
"firstTime": 1625553809,
"msg_type": "209",
"scan_time": "",
"ip": "1.1.1.1",
"tampered_url": "",
"hostRisk": "1.1.1.1(Asset1)",
"eventKey": "117830036",
"attack_state": 0,
"brief": "主机访问了Petya勒索病毒通信域名",
"password_autofill": "",
"tag": [
"Petya",
"勒索病毒"
],
"detectEngine": "安全日志分析引擎",
"threat_level": 3,
"dst_mac_addr": "",
"sub_attack_name": "勒索",
"asset_id": 5,
"vulnerability_description": "",
"scan_success": "",
"src_port": "",
"emergency": "emergent",
"sub_attack_type_name": "",
"branchId": "17",
"src_mac_addr": "",
"directory_browsing": "",
"sub_attack_type": "0",
"domain_name": "",
"rsp_email": "",
"src_ip": "0.0.0.0",
"event_evidence": "",
"role": 2,
"attachment": "",
"eventType": 1,
"recordDate": 20210706,
"classify_id": "",
"hostName": "",
"phishing_link": "",
"ruleId": "117830036",
"attack_time": "",
"attack_count": "",
"suspect_level": 2,
"branch_name": "Asset1",
"msg_sub_type": "4",
"downstream_traffic": "",
"data_collection_size": "",
"dst_ip": "1.1.1.1",
"log_time": 1625553809,
"principle": "Petya勒索病毒釆用（CVE-2017-0199) RTF漏洞进行钓鱼攻击，通过EternalBlue（永恒之蓝）和EternalRomance（永恒浪漫）漏洞横向传播，用户一旦感染，病毒会修改系统的MBR引导扇区，当电脑重启时，病毒代码会在Windows操作系统之前接管电脑，执行加密等恶意操作。当加密完成后，病毒要求受害者支付价值300美元的比特币之后，才会回复解密密钥。",
"upstream_traffic": "",
"vulnerability_name": "",
"stage": 4,
"count": 2,
"msg_count": "",
"server_sensative_directory": "",
"session_token": "",
"url": "",
"scan_count": "",
"event_content": "主机访问了Petya勒索病毒通信域名",
"solution": "1、确认该主机是否为DNS服务器或域控服务器（DNS代理），如果是请将该主机IP添加到失陷主机白名单即可；2、推荐使用深信服EDR专杀工具进行病毒查杀：<a href=\"http://edr.sangfor.com.cn/tool/SfabAntiBot.zip\" target=\"_blank\">http://edr.sangfor.com.cn/tool/SfabAntiBot.zip</a>3、如以上推荐工具查杀不出来，可使用第三方杀毒工具进行查杀；加固建议：1、下载安装补丁：<a href=\"https://docs.microsoft.com/zh-cn/security-updates/securitybulletins/2017/ms17-010\" target=\"_blank\">https://docs.microsoft.com/zh-cn/security-updates/securitybulletins/2017/ms17-010</a>日常维护：1、如无业务需要，建议关闭文件共享端口（139、445）；2、及时更新系统补丁，可以使用windows自动更新或采用腾讯管家等进行更新；3、对重要数据进行定期非本地备份；",
"email_from": "",
"email_to": "",
"dst_host": "",
"dst_port": "",
"module_name": "感染恶意文件",
"classify1_id": "",
"multi_deal_status": 0,
"data_collection_time": "",
"src_host": ""
}
```

## 2.安全告警日志

### 源字段定义

| 字段名 | 字段类型 | 字段含义 | 字段规则 |
| --- | --- | --- | --- |
| attack_classify_id | int | 攻击者资产分类 | 10000: 服务器20000: 终端50000: 互联网...含义同classify_id |
| attack_classify1_id_name | string | 攻击者资产分类 |  |
| attack_state | Int | 攻击结果 | 攻击结果：3=>失陷，2=>成功，1=>尝试，0=>失败 |
| dev_id | string | 设备id |  |
| dev_name | string | 设备名称 | 产生安全告警的设备 |
| module_type_name | string | 事件大类 |  |
| attack_type_name | string | 事件小类 |  |
| sub_attack_type_name | string | 攻击子类 |  |
| status_code | Int | 响应状态码 |  |
| event_desc | string | 事件描述 |  |
| updated_at | int | 记录更新时间 |  |
| brief | string | 告警描述 |  |
| suffer_branch_id | int | 受害者资产组ID |  |
| suffer_country | string | 受害者国家 |  |
| alert_id | int | 告警id |  |
| reliability | int | 威胁等级 | 具体见2.2 章节 |
| relation | string | 关系 |  |
| is_white | int | 是否白名单 | 具体见2.2 章节 |
| last_time | int | 最后发生该告警时间 |  |
| x_forwarded_for | inet | 代理IPs |  |
| module_type | int | 模块大类 |  |
| attack_type | int | 事件类型小类 |  |
| sub_attack_type | int | 事件类型子类 |  |
| suggest | string | 处置建议 |  |
| suffer_ip | inet | 受害者IP |  |
| tags | string | 标签 |  |
| damage | string | 危害 |  |
| multi_deal_status | string | 处置状态最终状态 | 0 => 未处置10=> 处理中 20=> 已忽略（目前没有了） 5=> 已挂起 30=> 已处理 |
| event_evidence | string | 告警举证信息 |  |
| suffer_classify_id | int | 受害者资产设备全类型Id | 10000: 服务器20000: 终端50000: 互联网...含义同classify_id |
| suffer_classify1_id_name | string | 受害者资产设备类型 |  |
| mining_stage | int | 挖矿阶段 | 0=>默认1=>建立通信 2=>登录矿池 3=>获取任务 4=>成功 |
| attack_direction | int | 访问方向 | 0=>无访问方向 1=>攻击者访问受害者 2=>受害者访问攻击者 用于归并 |
| log_ids | int | 安全日志在ES的索引ID |  |
| hash_id | hash_id | hash 归并字段 |  |
| engine | string | 安全事件引擎 |  |
| first_time | int | 首次发生该告警时间 |  |
| attack_port | int | 攻击者端口 |  |
| emergency | string | 紧急程度: | info=>信息,normal=> 一般,important=>重要,emergent=>紧急 |
| attack_province | string | 攻击省份 |  |
| suffer_branch_name | string | 受害者资产名称 |  |
| is_read | int | 是否已读 |  |
| invasion_stage | int | 攻击阶段 |  |
| attack_ip | inet | 攻击者ip |  |
| suffer_port | int | 受害者端口 |  |
| principle | string | 原理 |  |
| ioc | string | IOC列表 |  |
| attack_branch_id | int | 攻击者资产组id |  |
| suffer_classify1_id | int | 受害者资产设备类型Id |  |
| suffer_asset_id | int | 受害者资产id |  |
| count | int | 告警发生次数 |  |
| attack_classify1_id | Int | 攻击者资产设备类型Id |  |
| analyze_suggest | string | 排查建议 |  |
| attack_asset_id | int | 攻击者资产id |  |
| asset_direction | int | 资产方向 | 0=>无资产方向 1=>外对内 2=>内对内 3=>内对外 |
| created_at | int | 记录创建时间 |  |
| attack_country | string | 攻击国家 |  |
| misreport | Int | 告警消减 | 0=> 未消减 1=>消减 |
| suffer_province | string | 受害者省份 |  |
| url | string | 统一资源定位符 |  |
| record_date | int | 记录日期 |  |
| net_action | int | 动作 | 1=>允许 2=> 拒绝 |
| attack_branch_name | string | 攻击者资产组名称 |  |
| hole_ids | int | 命中hole_id列表 |  |
| linkage_status | int | 联动状态 | 30=>处置成功 20=>处置失败 10=>处置中 0=>未处置 |

### 2.3 范例

```text
2022-01-26T10:11:18.468356+08:00 2022-01-26 10: 12:15|!alarm|!10.222.124.250|!{"attack_classify_id": 0, "attack_state": 3, "dev_id": "1740D4E7", "module_type_name": "账号攻击", "status_code": [], "event_desc": "命中自定义威胁情报指标", "updated_at": 1643163099, "brief": "自定义威胁情报", "suffer_branch_id": 16, "suffer_country": "未知", "alert_id": 2141000061, "reliability": 3, "relation": "{\"cond\":{\"hole_id\":\"${hole_ids}\",\"src_asset_id\":\"${suffer_asset_id}\"},\"from\":\"ngfw.security\",\"type\":\"es\"}", "is_white": 0, "last_time": 1643163089, "x_forwarded_for": [], "attack_type": 2, "sub_attack_type_name": "口令暴力破解", "suggest": "1、确认该主机是否是正常业务需要，如果是，将该主机IP添加到全局白名单即可；\\2、确认该行为是否内部同事人为操作，如果是，根据组织内部规章制度进行处理；\\3、排除以上两种情况，则该主机可能已被黑客控制沦为肉鸡，可参考以下方法处理：\\（1）不要打开来自未知或未经证明的发件人的电子邮件，不要运行邮件中的附件文件；\\（2）不要点击电子邮件中的不明链接，用户访问之前可以先检查网站信誉；\\（3）请注意备份重要文档。备份的最佳做法是采取3-2-1规则，即至少做三个副本，用两种不同格式保存，并将副本放在异地存储。\\推荐杀毒软件：\\<ahref=\"http://edr.sangfor.com.cn/tool/SfabAntiBot.zip\"target=\"_blank\">http://edr.sangfor.com.cn/tool/SfabAntiBot.zip</a>；", "suffer_ip": "1.1.1.1", "tags": "命中自定义威胁情报指标", "damage": "", "multi_deal_status": 0, "event_evidence": "具体情报: www.61house.com 解析IP: - 情报标签: [u'\\u81ea\\u5b9a\\u4e49-Telnet\\u8d26\\u53f7\\u7206\\u7834'] ", "suffer_classify1_id_name": "服务器", "suffer_classify_id": 10000, "mining_stage": 0, "attack_classify1_id_name": "未知", "attack_direction": 2, "log_ids": [8407928572688269324], "hash_id": "81b896841bbefd342beb3706ae0d0a14", "engine": "自定义威胁情报库", "first_time": 1643163089, "attack_port": 0, "emergency": "important", "sub_attack_type": 1, "attack_province": "未知", "suffer_branch_name": "Asset1", "is_read": 0, "module_type": 204, "invasion_stage": 6, "attack_ip": "0.0.0.0", "suffer_port": 58669, "principle": "", "ioc": ["www.61house.com"], "attack_branch_id": 0, "suffer_classify1_id": 1, "suffer_asset_id": 5, "count": 1, "attack_classify1_id": 0, "analyze_suggest": "1.通过深信服威胁情报中心（https://sec.sangfor.com.cn/analysis-platform）查看情报详情。\\2.如已部署深信服终端安全产品（深信服>终端安全EDR），推荐配置联动功能，EDR产品病毒检测日志可上报到SIP平台进行处置响应，并可对终端下发联动扫描，https://edr.sangfor.com.cn/#/introduction/edr，如未部署深信服终端安全产品>（深信服终端安全EDR），推荐使用深信服病毒专杀工具进行病毒查杀，https://edr.sangfor.com.cn/#/introduction/bot_net。\\3.如果EDR以及其他杀软没有排查到可疑文件，可以通过内存分析工具定位到请求恶意情报的进程并进一步分析进程是否可疑。", "dev_name": "感知平台数据构造平台(10.222.2.122)", "attack_asset_id": 0, "asset_direction": 1, "created_at": 1643163099, "attack_country": "未知", "misreport": 0, "suffer_province": "未知", "url": [], "record_date": 20220126, "net_action": 0, "attack_branch_name": "", "hole_ids": [141000061], "attack_type_name": "账号爆破", "linkage_status": 0}
```

### 2.4 数据json格式

```text
{
"attack_classify_id": 0,
"attack_state": 3,
"dev_id": "1740D4E7",
"module_type_name": "账号攻击",
"status_code": [],
"event_desc": "命中自定义威胁情报指标",
"updated_at": 1643163099,
"brief": "自定义威胁情报",
"suffer_branch_id": 16,
"suffer_country": "未知",
"alert_id": 2141000061,
"reliability": 3,
"relation": "{\"cond\":{\"hole_id\":\"${hole_ids}\",\"src_asset_id\":\"${suffer_asset_id}\"},\"from\":\"ngfw.security\",\"type\":\"es\"}",
"is_white": 0,
"last_time": 1643163089,
"x_forwarded_for": [],
"attack_type": 2,
"sub_attack_type_name": "口令暴力破解",
"suggest": "1、确认该主机是否是正常业务需要，如果是，将该主机IP添加到全局白",
"suffer_ip": "1.1.1.1",
"tags": "命中自定义威胁情报指标",
"damage": "",
"multi_deal_status": 0,
"event_evidence": "具体情报: www.61house.com 解析IP: - 情报标签: [u'\\u81ea\\u5b9a\\u4e49-Telnet\\u8d26\\u53f7\\u7206\\u7834'] ",
"suffer_classify1_id_name": "服务器",
"suffer_classify_id": 10000,
"mining_stage": 0,
"attack_classify1_id_name": "未知",
"attack_direction": 2,
"log_ids": [
8407928572688269324
],
"hash_id": "81b896841bbefd342beb3706ae0d0a14",
"engine": "自定义威胁情报库",
"first_time": 1643163089,
"attack_port": 0,
"emergency": "important",
"sub_attack_type": 1,
"attack_province": "未知",
"suffer_branch_name": "Asset1",
"is_read": 0,
"module_type": 204,
"invasion_stage": 6,
"attack_ip": "0.0.0.0",
"suffer_port": 58669,
"principle": "",
"ioc": [
"www.61house.com"
],
"attack_branch_id": 0,
"suffer_classify1_id": 1,
"suffer_asset_id": 5,
"count": 1,
"attack_classify1_id": 0,
"analyze_suggest": "1.通过深信服威胁情报中心（https://sec.sangfor.com.cn/analysis-platform）查看情报详情。\\2.如已部署深信服终端安全产品（深信服>终端安全EDR），推荐配置联动功能，EDR产品病毒检测日志可上报到SIP平台进行处置响应，并可对终端下发联动扫描，https://edr.sangfor.com.cn/#/introduction/edr，如未部署深信服终端安全产品>（深信服终端安全EDR），推荐使用深信服病毒专杀工具进行病毒查杀，https://edr.sangfor.com.cn/#/introduction/bot_net。\\3.如果EDR以及其他杀软没有排查到可疑文件，可以通过内存分析工具定
位到请求恶意情报的进程并进一步分析进程是否可疑。",
"dev_name": "感知平台数据构造平台(10.222.2.122)",
"attack_asset_id": 0,
"asset_direction": 1,
"created_at": 1643163099,
"attack_country": "未知",
"misreport": 0,
"suffer_province": "未知",
"url": [],
"record_date": 20220126,
"net_action": 0,
"attack_branch_name": "",
"hole_ids": [141000061],
"attack_type_name": "账号爆破",
"linkage_status": 0
}
```

