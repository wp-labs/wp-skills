# WPL 解析字段汇总：`sxf_edr`

> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。

- WPL：`models/wpl/sxf_edr/parse.wpl`
- 样本：`data/in_dat/sxf_edr/gen.dat`
- 样本 SHA-256：`271f0a6a1e37c008a17254949a1381b6a6b8c2b58b9bfed24d624f5d55f773cd`（用于保证重复生成结果可复核）
- 输入：18 条；逐条解析成功：18；失败：0；未运行：0

## 字段汇总

| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |
| --- | --- | ---: | --- | --- |
| `_` | `ignore` | 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18 | {} | 否 |
| `_id` | `chars` | 1, 3, 4, 5, 6 | FAKERTJLAT000287C1AECED5B15016763388204；FAKERTJLAT000287C1AECED5B15016763402140；6C941E33DDA773F19AEF2F21203863542E053D94 | 是 |
| `_id/$oid` | `chars` | 2 | 63ea5df9e1382371fa79559f | 否 |
| `access_ip` | `ip` | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18 | 11.0.27.5 | 否 |
| `access_time` | `time` | 1, 2, 3, 4, 5, 6, 7 | 2026-09-02T04:04:09；2026-09-02T04:48:10；2026-09-02T04:29:11 | 是 |
| `agent_id` | `chars, ignore` | 1, 2, 3, 4, 5, 6 | 2684023760；3815169755；3358992609 | 是 |
| `alert_describe` | `chars` | 2 | 访问 lemonduck 挖矿的通信域名 | 是 |
| `alert_id` | `chars` | 2, 8, 10, 11, 12, 13, 18 | 94882787-9505-49d4-9024-20DC93AF579B；2141000061；217980004 | 是 |
| `alert_ids[0]` | `digit` | 14, 15, 16, 17 | 217900011；217900001；217743007 | 否 |
| `alert_level` | `digit` | 2 | 4 | 是 |
| `analyze_suggest` | `chars` | 8, 10, 11, 12, 13, 18 | 1.通过深信服威胁情报中心（https://sec.sangfor.com.cn/analysis-platform）查看情报详情。\\2.如已部署深信服终端安全产品（深信服>终端安全 EDR），推荐配置联动功能，EDR 产品病毒检测日志可上报到 SIP 平台进行处置响应，并可对终端下发联动扫描，https://edr.sangfor.com.cn/#/i…；；1. 查看数据包URL是否有明显的“..\\”字符串，排查是否为正常业务请求，如果存在非用户正常业务则为正报。 | 是 |
| `asset_direction` | `chars` | 8, 10, 11, 12, 13, 18 | 1 | 是 |
| `asset_id` | `digit` | 9 | 5 | 否 |
| `att_src` | `chars` | 1 | 10.99.0.4 | 是 |
| `att_times` | `digit` | 1 | 110 | 是 |
| `attachment` | `chars` | 9, 14, 15, 16, 17 |  | 否 |
| `attack_asset_id` | `chars` | 8, 10, 11, 12, 13, 18 | 0 | 是 |
| `attack_branch_id` | `chars` | 8, 10, 11, 12, 13, 18 | 0 | 是 |
| `attack_branch_name` | `chars` | 8, 10, 11, 12, 13, 18 |  | 是 |
| `attack_classify1_id` | `chars` | 8, 10, 11, 12, 13, 18 | 0；5 | 是 |
| `attack_classify1_id_name` | `chars` | 8, 10, 11, 12, 13 | 未知 | 是 |
| `attack_classify_id` | `chars` | 8, 10, 11, 12, 13, 18 | 0；50000 | 是 |
| `attack_count` | `chars` | 9, 14, 15, 16, 17 | 0； | 否 |
| `attack_country` | `chars` | 8, 10, 11, 12, 13, 18 | 未知；中国 | 是 |
| `attack_direction` | `chars` | 8, 10, 11, 12, 13, 18 | 2；1 | 是 |
| `attack_ip` | `ip` | 8, 10, 11, 12, 13, 18 | 11.0.27.5 | 是 |
| `attack_port` | `digit` | 8, 10, 11, 12, 13, 18 | 0；43210 | 是 |
| `attack_province` | `chars` | 8, 10, 11, 12, 13, 18 | 未知；山西省；河北省 | 是 |
| `attack_state` | `digit` | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18 | 3；0；1 | 是 |
| `attack_time` | `chars` | 9, 14, 15, 16, 17 |  | 否 |
| `attack_type` | `chars` | 8, 10, 11, 12, 13, 18 | 2；3 | 是 |
| `attack_type_name` | `chars` | 8, 10, 11, 12, 13, 18 | 账号爆破；网站扫描；爬虫工具 | 是 |
| `attck_msg[0]/attck_id` | `chars` | 2 | TA0011.T1071.004 | 否 |
| `attck_msg[0]/count` | `digit` | 2 | 1 | 否 |
| `branchId` | `chars` | 9, 14, 15, 16, 17 | 17；2；1 | 是 |
| `branch_name` | `chars` | 9, 14, 15, 16, 17 | Asset1；DMZ区；内网IP范围 | 是 |
| `brief` | `chars` | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18 | 自定义威胁情报；主机访问了 Petya 勒索病毒通信域名；快速网站扫描探测 | 是 |
| `chars` | `chars` | 1, 2, 3, 4, 5, 6 |  | 否 |
| `classify1_id` | `chars` | 9, 14, 15, 16, 17 | ；1；2 | 是 |
| `classify_id` | `chars` | 9, 14, 15, 16, 17 | ；11300；10000 | 是 |
| `count` | `digit` | 3, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18 | 1001；1；2 | 是 |
| `create_time` | `digit` | 4 | 1788333072 | 否 |
| `created_at` | `chars` | 8, 10, 11, 12, 13, 18 | 1788315099；1788316746；1788281581 | 是 |
| `current_process` | `{'array': 'obj'}` | 3 | [{"meta":"obj","name":"obj","value":{"Obj":{"ctime":{"meta":"digit","name":"ctime","value":{"Digit":1788314614}},"desc":{"meta":"chars","name":"desc","value":{"Chars":""}},"md5":{… | 是 |
| `damage` | `chars` | 8, 10, 11, 12, 13, 18 | ；攻击者可以利用扫描工具获取网站敏感信息以及安全漏洞。；攻击者在浏览器的请求连接中添加额外的 ../ , ..\\ 或者编码字符(如UTF-7或者Unicode字符)，可以访问到服务器上网站目录之外的目录 | 是 |
| `data_collection_size` | `chars` | 9, 14, 15, 16, 17 |  | 否 |
| `data_collection_time` | `chars` | 9, 14, 15, 16, 17 |  | 是 |
| `dealStatus` | `chars` | 9, 14, 15, 16, 17 | ；1；0 | 是 |
| `detail[0]/att_times` | `digit` | 1 | 103 | 否 |
| `detail[0]/duration` | `chars` | 1 | 1380 | 否 |
| `detail[0]/found_time` | `digit` | 1 | 1788313223 | 否 |
| `detail[0]/freeze_user_time` | `digit` | 1 | 30 | 否 |
| `detail[0]/serv_type` | `chars` | 1 | SSH | 否 |
| `detail[0]/succ_freeze` | `digit` | 1 | 1 | 否 |
| `detail[0]/user` | `chars` | 1 | faker_tjl | 否 |
| `detail[1]/att_times` | `digit` | 1 | 102 | 否 |
| `detail[1]/duration` | `chars` | 1 | 1380 | 否 |
| `detail[1]/found_time` | `digit` | 1 | 1788313222 | 否 |
| `detail[1]/freeze_user_time` | `digit` | 1 | 30 | 否 |
| `detail[1]/serv_type` | `chars` | 1 | SSH | 否 |
| `detail[1]/succ_freeze` | `digit` | 1 | 1 | 否 |
| `detail[1]/user` | `chars` | 1 | faker_tjl | 否 |
| `detail[2]/att_times` | `digit` | 1 | 101 | 否 |
| `detail[2]/duration` | `chars` | 1 | 1380 | 否 |
| `detail[2]/found_time` | `digit` | 1 | 1788313221 | 否 |
| `detail[2]/freeze_user_time` | `digit` | 1 | 30 | 否 |
| `detail[2]/serv_type` | `chars` | 1 | SSH | 否 |
| `detail[2]/succ_freeze` | `digit` | 1 | 1 | 否 |
| `detail[2]/user` | `chars` | 1 | faker_tjl | 否 |
| `detail[3]/att_times` | `digit` | 1 | 100 | 否 |
| `detail[3]/duration` | `chars` | 1 | 1380 | 否 |
| `detail[3]/found_time` | `digit` | 1 | 1788313220 | 否 |
| `detail[3]/freeze_user_time` | `digit` | 1 | 30 | 否 |
| `detail[3]/serv_type` | `chars` | 1 | SSH | 否 |
| `detail[3]/succ_freeze` | `digit` | 1 | 1 | 否 |
| `detail[3]/user` | `chars` | 1 | faker_tjl | 否 |
| `details` | `{'array': 'obj'}` | 2 | [{"meta":"obj","name":"obj","value":{"Obj":{"action_time":{"meta":"digit","name":"action_time","value":{"Digit":1788279003062}},"alert_id":{"meta":"chars","name":"alert_id","value… | 是 |
| `detectEngine` | `chars` | 9, 14, 15, 16, 17 | 安全日志分析引擎；攻击行为分析引擎 | 是 |
| `detect_engine` | `ignore` | 5 | {} | 否 |
| `dev_id` | `chars` | 8, 10, 11, 12, 13, 18 | 1740D4E7；74071984；93CD46E3 | 是 |
| `dev_name_ori` | `chars` | 8, 10, 11, 12, 13, 18 | 感知平台数据构造平台(10.222.2.122)；SANGFOR STA(10.100.10.9)；数据区AF(10.100.10.103) | 是 |
| `directory_browsing` | `chars` | 9, 14, 15, 16, 17 |  | 否 |
| `domain_name` | `chars` | 3, 9, 14, 15, 16, 17 | faker.tjl.16763402140.com； | 是 |
| `downstream_traffic` | `chars` | 9, 14, 15, 16, 17 |  | 否 |
| `dst_branch_id` | `chars` | 14, 15, 16, 17 | 0；1 | 是 |
| `dst_branch_name` | `chars` | 14, 15, 16, 17 | Internet；内网IP范围 | 是 |
| `dst_host` | `chars` | 9, 14, 15, 16, 17 |  | 是 |
| `dst_ip` | `ip` | 9, 14, 15, 16, 17 | 11.0.27.5 | 是 |
| `dst_mac_addr` | `chars` | 9, 14, 15, 16, 17 |  | 是 |
| `dst_port` | `chars` | 9, 14, 15, 16, 17 | 0； | 是 |
| `email_from` | `chars` | 9, 14, 15, 16, 17 |  | 是 |
| `email_to` | `chars` | 9, 14, 15, 16, 17 |  | 是 |
| `emergency` | `chars` | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18 | important；emergent；normal | 是 |
| `endpoint` | `ignore` | 6 | {} | 否 |
| `engine` | `chars` | 8, 10, 11, 12, 13, 18 | 自定义威胁情报库；侦察检测模型库；攻击利用检测模型库 | 是 |
| `eventKey` | `chars` | 9, 14, 15, 16, 17 | 117830036；117900011；117900001 | 是 |
| `eventType` | `chars` | 9, 14, 15, 16, 17 | 1；0 | 是 |
| `event_content` | `chars` | 9, 14, 15, 16, 17 | 主机访问了 Petya 勒索病毒通信域名；中威胁病毒文件（aES-EDR）；高威胁病毒文件（aES-EDR） | 是 |
| `event_desc` | `chars` | 8, 10, 11, 12, 13, 18 | 命中自定义威胁情报指标；爬虫BaiduSpider扫描；YisouSpider网站恶意爬虫 | 是 |
| `event_evidence` | `chars` | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18 | 具体情报: www.61house.com 解析 IP: - 情报标签: [u'\\u81ea\\u5b9a\\u4e49-Telnet\\u8d26\\u53f7\\u7206\\u7834']；；url路径: www.hniu.cn/system/resource/code/news/click/dynclicks.jsp?clickid=3475&owner=1560488765&clicktype=wbnews 状态码: 0 请求头: GET /system/resource/code/news/click/dynclicks.jsp?clic… | 是 |
| `event_risk_level` | `digit` | 3 | 1 | 是 |
| `event_risk_type` | `chars` | 3 | 勒索病毒 | 否 |
| `event_type` | `chars` | 1, 5, 6 | 暴力破解；WebShell；Powershell执行 | 是 |
| `file_count` | `digit` | 3 | 5 | 否 |
| `file_ctime` | `ignore` | 5 | {} | 否 |
| `file_md5` | `chars` | 4, 5 | 7e5432f32a3b6f25666e0cc9acff00bf；4e23253a63fd146399ac1bf79102e807 | 是 |
| `file_path` | `chars` | 3, 4, 5 | c:\\users\\administrator\\desktop\\domaintool\\x64\\childproc\\test_le9mwv.exe；c:\\users\\fc\\desktop\\tr-shopbot\\7e5432f32a3b6f25666e0cc9acff00bf；c:\\wamp\\www\\0dcbe4048a94e115fab3ee73722b2322.php | 是 |
| `file_size` | `chars` | 5 | 29760 | 是 |
| `file_type` | `ignore` | 5 | {} | 否 |
| `find_type` | `ignore` | 5, 6 | {} | 否 |
| `firstTime` | `digit` | 9, 14, 15, 16, 17 | 1788331409；1788307700；1788292341 | 否 |
| `first_time` | `time` | 8, 10, 11, 12, 13, 18 | 2026-09-02T02:11:29；2026-09-02T02:38:39；2026-09-02T07:30:01 | 是 |
| `found_time` | `time` | 1, 2, 3, 4, 5, 6 | 2026-09-02T01:40:20；2026-09-01T16:10:03.062；2026-09-02T02:03:34 | 是 |
| `hash_id` | `chars` | 8, 10, 11, 12, 13, 18 | 81b896841bbefd342beb3706ae0d0a14；7734be75e51244f5ba2388099ed40bca；b64173f3c738990ec88d919e6d2b0e86 | 是 |
| `hole_ids` | `{'array': 'digit'}` | 10, 11, 12, 13 | [{"meta":"digit","name":"hole_ids","value":{"Digit":13100589}}]；[{"meta":"digit","name":"hole_ids","value":{"Digit":13100556}}]；[{"meta":"digit","name":"hole_ids","value":{"Digit":13050044}},{"meta":"digit","name":"hole_ids","value":{"Digit":13050045}},{"meta":"digit","name":"hole_ids","value":{"Digit":130… | 是 |
| `hole_ids[0]` | `digit` | 8, 18 | 141000061；13050044 | 否 |
| `hostName` | `chars` | 9, 14, 15, 16, 17 | ；localhost.localdomain；WIN-9AGA2I0JI9N | 是 |
| `hostRisk` | `chars` | 9, 14, 15, 16, 17 | 1.1.1.1(Asset1)；172.17.8.2(DMZ区)；10.26.1.230(内网IP范围) | 是 |
| `host_name` | `chars` | 1, 2, 4, 5, 6 | sangfor；WIN-VKGJD337IDL；DESKTOP-ARRA948 | 是 |
| `invasion_stage` | `chars` | 8, 10, 11, 12, 13, 18 | 6；3；2 | 是 |
| `ioc` | `{'array': 'auto'}, {'array': 'chars'}` | 8, 10, 11, 12, 13, 18 | [{"meta":"chars","name":"ioc","value":{"Chars":"www.61house.com"}}]；[] | 是 |
| `ip` | `chars` | 9, 14, 15, 16, 17 | 11.0.27.5 | 是 |
| `iplist` | `chars, ip` | 1, 2, 3, 4, 5, 6 | 11.0.27.5 | 是 |
| `is_read` | `chars` | 8, 10, 11, 12, 13, 18 | 0 | 是 |
| `is_white` | `chars` | 8, 10, 11, 12, 13 | 0 | 是 |
| `last_access_time` | `digit` | 3 | 1788348765 | 否 |
| `last_time` | `chars` | 8, 10, 11, 12, 13, 18 | 1788315089；1788332140；1788332490 | 是 |
| `linkage_status` | `chars` | 8, 10, 11, 12, 13, 18 | 0 | 是 |
| `log_ids[0]` | `digit` | 8, 10, 11, 12, 13, 18 | 8407928572688269324；6252140443322351808；6252163938806726848 | 否 |
| `log_time` | `time` | 9, 14, 15, 16, 17 | 2026-09-02T06:43:29；2026-09-02T00:54:07；2026-09-02T00:54:06 | 是 |
| `match_pros[0]` | `chars` | 2 | powershell.exe | 否 |
| `mining_stage` | `chars` | 8, 10, 11, 12, 13 | 0 | 是 |
| `misreport` | `chars` | 8, 10, 11, 12, 13, 18 | 0 | 是 |
| `module_file[0]/ctime` | `digit` | 3 | 1788314614 | 否 |
| `module_file[0]/desc` | `chars` | 3 |  | 否 |
| `module_file[0]/md5` | `chars` | 3 | a7e3841e2be78e876ece1cc7959d810b | 否 |
| `module_file[0]/path` | `chars` | 3 | c:\\users\\administrator\\desktop\\domaintool\\x64\\dll\\pcre2-8.dll | 否 |
| `module_file[0]/sign` | `chars` | 3 | Sangfor Technologies Inc. | 否 |
| `module_file[0]/size` | `digit` | 3 | 430848 | 否 |
| `module_file[0]/state` | `digit` | 3 | 0 | 否 |
| `module_file[0]/type` | `digit` | 3 | 2 | 否 |
| `module_name` | `chars` | 9, 14, 15, 16, 17 | 感染恶意文件；感染病毒；脆弱性风险 | 是 |
| `module_type` | `chars` | 8, 10, 11, 12, 13, 18 | 204；201；208 | 是 |
| `module_type_name` | `chars` | 8, 10, 11, 12, 13, 18 | 账号攻击；服务探测；黑客工具 | 是 |
| `msg_count` | `chars` | 9, 14, 15, 16, 17 |  | 否 |
| `msg_sub_type` | `chars` | 9, 14, 15, 16, 17 | 4；12 | 是 |
| `msg_type` | `chars` | 9, 14, 15, 16, 17 | 209；94 | 是 |
| `multi_deal_status` | `chars` | 8, 9, 10, 11, 12, 13, 18 | 0；30 | 是 |
| `net_action` | `chars` | 8, 10, 11, 12, 13, 18 | 0；1；2 | 是 |
| `parent_process` | `{'array': 'obj'}` | 3 | [{"meta":"obj","name":"obj","value":{"Obj":{"ctime":{"meta":"digit","name":"ctime","value":{"Digit":1788314614}},"desc":{"meta":"chars","name":"desc","value":{"Chars":""}},"md5":{… | 是 |
| `password_autofill` | `chars` | 9, 14, 15, 16, 17 |  | 否 |
| `phishing_link` | `chars` | 9, 14, 15, 16, 17 |  | 否 |
| `pri` | `ignore` | 1, 2, 3, 4, 5, 6, 7, 10, 11, 12, 13, 14, 15, 16, 17 | {} | 否 |
| `principle` | `chars` | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18 | ；Petya 勒索病毒釆用（CVE-2017-0199) RTF 漏洞进行钓鱼攻击，通过 EternalBlue（永恒之蓝）和 EternalRomance（永恒浪漫）漏洞横向传播，用户一旦感染，病毒会修改系统的 MBR 引导扇区，当电脑重启时，病毒代码会在 Windows 操作系统之前接管电脑，执行加密等恶意操作。当加密完成后，病毒要求受害者支付价值 30…；恶意扫描工具可以通过内置字典探测网站目录结构，发现网站安全漏洞。 | 是 |
| `recordDate` | `chars` | 9, 14, 15, 16, 17 | 20260902 | 是 |
| `record_date` | `chars` | 8, 10, 11, 12, 13, 18 | 20260902 | 是 |
| `relation` | `chars` | 8, 10, 11, 12, 13 | {\"cond\":{\"hole_id\":\"${hole_ids}\",\"src_asset_id\":\"${suffer_asset_id}\"},\"from\":\"ngfw.security\",\"type\":\"es\"}；{\"cond\":{\"attack_state\":\"${attack_state}\",\"attack_type\":\"${attack_type}\",\"dst_asset_id\":\"${suffer_asset_id}\",\"hole_id\":\"${hole_ids}\",\"module_type\":\"${module_t… | 是 |
| `reliability` | `chars` | 8, 10, 11, 12, 13, 18 | 3；2 | 是 |
| `risk_level` | `digit` | 4 | 0 | 是 |
| `risk_type` | `digit` | 2 | 2 | 是 |
| `role` | `chars` | 9, 14, 15, 16, 17 | 2；1 | 是 |
| `rsp_email` | `chars` | 9, 14, 15, 16, 17 |  | 否 |
| `ruleId` | `chars` | 9, 14, 15, 16, 17 | 117830036；117900011；117900001 | 是 |
| `save_time` | `digit` | 2 | 1788364665000 | 否 |
| `scan_count` | `chars` | 9, 14, 15, 16, 17 | 0； | 是 |
| `scan_eng` | `ignore` | 6 | {} | 否 |
| `scan_success` | `chars` | 9, 14, 15, 16, 17 |  | 否 |
| `scan_time` | `chars` | 9, 14, 15, 16, 17 |  | 否 |
| `serv_type` | `chars` | 1 | SSH | 是 |
| `server_sensative_directory` | `chars` | 9, 14, 15, 16, 17 |  | 是 |
| `session_token` | `chars` | 9, 14, 15, 16, 17 |  | 是 |
| `solution` | `chars` | 9, 14, 15, 16, 17 | 1、确认该主机是否为 DNS 服务器或域控服务器（DNS 代理），如果是请将该主机 IP 添加到失陷主机白名单即可；2、推荐使用深信服 EDR 专杀工具进行病毒查杀：<a href=\"http://edr.sangfor.com.cn/tool/SfabAntiBot.zip\"target=\"_blank\">http://edr.sangfor.c…；1、可联动aES-EDR设备对主机存在的病毒文件进行处置，aES-EDR会将威胁文件进行隔离（备份到隔离区，并将本地文件删除）；1.建议修改成字母、数字、特殊字符间两者或三者组合且长度大于8位的密码。 | 是 |
| `src_branch_id` | `chars` | 14, 15, 16, 17 | 2；1 | 是 |
| `src_branch_name` | `chars` | 14, 15, 16, 17 | DMZ区；内网IP范围 | 是 |
| `src_host` | `chars` | 9, 14, 15, 16, 17 |  | 是 |
| `src_ip` | `ip` | 9, 14, 15, 16, 17 | 11.0.27.5 | 是 |
| `src_mac_addr` | `chars` | 9, 14, 15, 16, 17 |  | 是 |
| `src_port` | `chars` | 9, 14, 15, 16, 17 | 0； | 是 |
| `stage` | `chars` | 9, 14, 15, 16, 17 | 4；6；1 | 是 |
| `state` | `chars, digit` | 1, 3, 4, 5, 6 | 未处理；11；已处理 | 是 |
| `status_code` | `digit` | 13 | 404 | 是 |
| `sub_attack_name` | `chars` | 9, 14, 15, 16, 17 | 勒索；普通病毒；弱口令 | 是 |
| `sub_attack_type` | `chars` | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18 | 1；0；7 | 是 |
| `sub_attack_type_name` | `chars` | 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18 | 口令暴力破解；；普通病毒 | 是 |
| `suffer_asset_id` | `chars` | 8, 10, 11, 12, 13, 18 | 5；119 | 是 |
| `suffer_branch_id` | `chars` | 8, 10, 11, 12, 13, 18 | 16；2 | 是 |
| `suffer_branch_name` | `chars` | 8, 10, 11, 12, 13, 18 | Asset1；DMZ区 | 是 |
| `suffer_classify1_id` | `chars` | 8, 10, 11, 12, 13, 18 | 1 | 是 |
| `suffer_classify1_id_name` | `chars` | 8, 10, 11, 12, 13, 18 | 服务器 | 是 |
| `suffer_classify_id` | `chars` | 8, 10, 11, 12, 13, 18 | 10000；11300 | 是 |
| `suffer_country` | `chars` | 8, 10, 11, 12, 13, 18 | 未知；中国 | 是 |
| `suffer_ip` | `ip` | 8, 10, 11, 12, 13, 18 | 11.0.27.5 | 是 |
| `suffer_port` | `digit` | 8, 10, 11, 12, 13, 18 | 58669；8008；8080 | 是 |
| `suffer_province` | `chars` | 8, 10, 11, 12, 13, 18 | 未知；上海市 | 是 |
| `suggest` | `chars` | 8, 10, 11, 12, 13, 18 | 1、确认该主机是否是正常业务需要，如果是，将该主机 IP 添加到全局白名单即可；\\2、确认该行为是否内部同事人为操作，如果是，根据组织内部规章制度进行处理；\\3、排除以上两种情况，则该主机可能已被黑客控制沦为肉鸡，可参考以下方法处理：\\（1）不要打开来自未知或未经证明的发件人的电子邮件，不要运行邮件中的附件文件；\\（2）不要点击电子邮件中的不明链接…；1. 升级业务系统版本至最新版本。\\n\\n2. 使用下一代防火墙新建一条安全防护策略，启用Web应用防护功能；1. 请修改应用程序代码，勿在网页请求参数中传递目录访问标识符。\\n\\n2. 使用下一代防火墙新建一条安全防护策略，启用Web应用防护功能。 | 是 |
| `suspect_level` | `chars` | 9, 14, 15, 16, 17 | 2；3 | 是 |
| `symbol` | `symbol` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18 | anti_bfa；adv_threat_log；botnet | 否 |
| `tag` | `chars` | 14, 15, 16, 17 | 中威胁病毒文件（aES-EDR）；高威胁病毒文件（aES-EDR）；Web弱口令 | 是 |
| `tag[0]` | `chars` | 9 | Petya | 否 |
| `tag[1]` | `chars` | 9 | 勒索病毒 | 否 |
| `tags` | `chars` | 8, 10, 11, 12, 13, 18 | 命中自定义威胁情报指标；爬虫BaiduSpider扫描；YisouSpider网站恶意爬虫 | 是 |
| `tampered_url` | `chars` | 9, 14, 15, 16, 17 |  | 否 |
| `threat_define` | `digit` | 10, 11, 12, 13 | 68；36 | 否 |
| `threat_file` | `chars` | 4, 5 | Suspicious.Win32.Save.a；faker.tjl.Backdoor.PHP | 是 |
| `threat_level` | `chars` | 9, 14, 15, 16, 17 | 3；2 | 是 |
| `threat_name` | `chars` | 6 | powershell脚本执行 | 是 |
| `threat_process` | `chars` | 6 | c:\\windows\\system32\\windowspowershell\\v1.0\\powershell.exe | 是 |
| `threat_process_params` | `chars` | 6 | powershell.exe -ExecutionPolicy Restricted -Command  $Res = 0; $Infs = Get-Item -Path ($env:WinDir + '\\inf\\*.inf'); foreach ($Inf in $Infs) { $Data = Get-Content $Inf.FullName; … | 是 |
| `time` | `digit, ignore, time` | 1, 3, 4, 5, 6, 8, 9, 18 | 1788313220；1788314614；1788335066 | 是 |
| `time2` | `time` | 8, 18 | 2026-09-02T10:12:15；2026-09-02T09:10:00 | 否 |
| `unhandle_file_count` | `digit` | 3 | 5 | 否 |
| `update_time` | `time` | 10, 11, 12, 13, 14, 15, 16, 17 | 2026-09-02T15:00:49；2026-09-02T15:07:10；2026-09-02T09:12:07 | 是 |
| `updated_at` | `chars` | 8, 10, 11, 12, 13, 18 | 1788315099；1788332163；1788332521 | 是 |
| `upstream_traffic` | `chars` | 9, 14, 15, 16, 17 |  | 否 |
| `url` | `chars, {'array': 'chars'}` | 9, 10, 11, 12, 13, 14, 15, 16, 17 | ；[{"meta":"chars","name":"url","value":{"Chars":"www.hniu.cn/system/resource/code/news/click/dynclicks.jsp?clickid=3475&owner=1560488765&clicktype=wbnews"}},{"meta":"chars","name":…；[{"meta":"chars","name":"url","value":{"Chars":"hniu.cn/system/resource/code/news/click/dynclicks.jsp?clickid=8501&owner=1560488765&clicktype=wbnews"}},{"meta":"chars","name":"url… | 是 |
| `url[0]` | `chars` | 18 | http://10.0.0.20/../../etc/passwd | 否 |
| `user` | `chars` | 1 | faker_tjl | 是 |
| `virus_db_version` | `ignore` | 5 | {} | 否 |
| `virus_name` | `chars` | 4 | Suspicious.Win32.Save.a | 是 |
| `virus_type` | `chars` | 4 | 木马病毒 | 是 |
| `vulnerability_description` | `chars` | 9, 14, 15, 16, 17 |  | 否 |
| `vulnerability_name` | `chars` | 9, 14, 15, 16, 17 |  | 否 |
| `x_forwarded_for` | `{'array': 'chars'}` | 10, 11, 12, 13 | [{"meta":"chars","name":"x_forwarded_for","value":{"Chars":"11.0.27.5"}},{"meta":"chars","name":"x_forwarded_for","value":{"Chars":"11.0.27.5"}},{"meta":"chars","name":"x_forwarde…；[{"meta":"chars","name":"x_forwarded_for","value":{"Chars":"11.0.27.5"}}] | 是 |
| `x_forwarded_for[0]` | `chars` | 18 | 11.0.27.5 | 否 |

## WPL rule 字段声明

| rule | 捕获字段 |
| --- | --- |
| `cs_attack_alert_log/adv_threat_log` | `alert_describe`, `alert_id`, `alert_level`, `current_process`, `details`, `found_time`, `host_name`, `iplist`, `parent_process`, `risk_type` |
| `cs_attack_alert_log/anti_bfa` | `_id`, `att_src`, `att_times`, `current_process`, `details`, `event_type`, `found_time`, `host_name`, `iplist`, `parent_process`, `serv_type`, `state`, `user` |
| `cs_attack_alert_log/botnet` | `_id`, `current_process`, `details`, `domain_name`, `event_risk_level`, `found_time`, `host_name`, `iplist`, `parent_process` |
| `cs_attack_alert_log/nofile_attack` | `_id`, `event_type`, `found_time`, `host_name`, `iplist`, `state`, `threat_name`, `threat_process`, `threat_process_params` |
| `cs_attack_alert_log/webshell` | `_id`, `event_type`, `file_md5`, `file_path`, `file_size`, `found_time`, `host_name`, `iplist`, `state`, `threat_file` |
| `ignore` | （无命名捕获） |
| `sip_atk_alarm_log` | `alert_id`, `analyze_suggest`, `asset_direction`, `attack_asset_id`, `attack_branch_id`, `attack_branch_name`, `attack_classify1_id`, `attack_classify1_id_name`, `attack_classify_id`, `attack_country`, `attack_direction`, `attack_ip`, `attack_port`, `attack_province`, `attack_state`, `attack_type`, `attack_type_name`, `brief`, `count`, `created_at`, `damage`, `dev_id`, `dev_name_ori`, `emergency`, `engine`, `event_desc`, `event_evidence`, `first_time`, `hash_id`, `hole_ids`, `invasion_stage`, `ioc`, `is_read`, `is_white`, `last_time`, `linkage_status`, `log_ids`, `mining_stage`, `misreport`, `module_type`, `module_type_name`, `multi_deal_status`, `net_action`, `principle`, `record_date`, `relation`, `reliability`, `status_code`, `sub_attack_type`, `sub_attack_type_name`, `suffer_asset_id`, `suffer_branch_id`, `suffer_branch_name`, `suffer_classify1_id`, `suffer_classify1_id_name`, `suffer_classify_id`, `suffer_country`, `suffer_ip`, `suffer_port`, `suffer_province`, `suggest`, `tags`, `updated_at`, `url`, `x_forwarded_for` |
| `sip_atk_alarm_log_v2` | `alert_id`, `analyze_suggest`, `asset_direction`, `attack_asset_id`, `attack_branch_id`, `attack_branch_name`, `attack_classify1_id`, `attack_classify1_id_name`, `attack_classify_id`, `attack_country`, `attack_direction`, `attack_ip`, `attack_port`, `attack_province`, `attack_state`, `attack_type`, `attack_type_name`, `brief`, `count`, `created_at`, `damage`, `dev_id`, `dev_name_ori`, `emergency`, `engine`, `event_desc`, `event_evidence`, `first_time`, `hash_id`, `hole_ids`, `invasion_stage`, `ioc`, `is_read`, `is_white`, `last_time`, `linkage_status`, `log_ids`, `mining_stage`, `misreport`, `module_type`, `module_type_name`, `multi_deal_status`, `net_action`, `principle`, `record_date`, `relation`, `reliability`, `status_code`, `sub_attack_type`, `sub_attack_type_name`, `suffer_asset_id`, `suffer_branch_id`, `suffer_branch_name`, `suffer_classify1_id`, `suffer_classify1_id_name`, `suffer_classify_id`, `suffer_country`, `suffer_ip`, `suffer_port`, `suffer_province`, `suggest`, `tags`, `updated_at`, `url`, `x_forwarded_for` |
| `sip_sec_event_log` | `alert_ids`, `attack_state`, `branchId`, `branch_name`, `brief`, `classify1_id`, `classify_id`, `count`, `data_collection_time`, `dealStatus`, `detectEngine`, `dst_branch_id`, `dst_branch_name`, `dst_host`, `dst_ip`, `dst_mac_addr`, `dst_port`, `email_from`, `email_to`, `emergency`, `eventKey`, `eventType`, `event_content`, `event_evidence`, `hostName`, `hostRisk`, `ip`, `log_time`, `module_name`, `msg_sub_type`, `msg_type`, `multi_deal_status`, `principle`, `recordDate`, `role`, `ruleId`, `scan_count`, `server_sensative_directory`, `session_token`, `solution`, `src_branch_id`, `src_branch_name`, `src_host`, `src_ip`, `src_mac_addr`, `src_port`, `stage`, `sub_attack_name`, `sub_attack_type`, `sub_attack_type_name`, `suspect_level`, `tag`, `threat_level`, `url` |
| `sip_sec_event_log_v2` | `alert_ids`, `attack_state`, `branchId`, `branch_name`, `brief`, `classify1_id`, `classify_id`, `count`, `data_collection_time`, `dealStatus`, `detectEngine`, `dst_branch_id`, `dst_branch_name`, `dst_host`, `dst_ip`, `dst_mac_addr`, `dst_port`, `email_from`, `email_to`, `emergency`, `eventKey`, `eventType`, `event_content`, `event_evidence`, `hostName`, `hostRisk`, `ip`, `log_time`, `module_name`, `msg_sub_type`, `msg_type`, `multi_deal_status`, `principle`, `recordDate`, `role`, `ruleId`, `scan_count`, `server_sensative_directory`, `session_token`, `solution`, `src_branch_id`, `src_branch_name`, `src_host`, `src_ip`, `src_mac_addr`, `src_port`, `stage`, `sub_attack_name`, `sub_attack_type`, `sub_attack_type_name`, `suspect_level`, `tag`, `threat_level`, `url` |
| `virus_event` | `_id`, `agent_id`, `file_md5`, `file_path`, `file_size`, `found_time`, `host_name`, `iplist`, `risk_level`, `state`, `virus_name`, `virus_type` |

## 逐条解析状态

| 样本行 | 状态 | 字段数 | 错误 |
| ---: | --- | ---: | --- |
| 1 | `OK` | 48 |  |
| 2 | `OK` | 22 |  |
| 3 | `OK` | 32 |  |
| 4 | `OK` | 22 |  |
| 5 | `OK` | 25 |  |
| 6 | `OK` | 22 |  |
| 7 | `OK` | 7 |  |
| 8 | `OK` | 67 |  |
| 9 | `OK` | 73 |  |
| 10 | `OK` | 70 |  |
| 11 | `OK` | 70 |  |
| 12 | `OK` | 70 |  |
| 13 | `OK` | 71 |  |
| 14 | `OK` | 76 |  |
| 15 | `OK` | 76 |  |
| 16 | `OK` | 76 |  |
| 17 | `OK` | 76 |  |
| 18 | `OK` | 65 |  |
