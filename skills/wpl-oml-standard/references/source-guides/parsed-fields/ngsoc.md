# WPL 解析字段汇总：`ngsoc`

> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。

- WPL：`models/wpl/ngsoc/parse.wpl`
- 样本：`data/in_dat/ngsoc/gen.dat`
- 样本 SHA-256：`a1e5d42bacc67d062eda8c745882bcd0a93cb2f5e6615ed8d3d78bcf979f83dd`（用于保证重复生成结果可复核）
- 输入：53 条；逐条解析成功：53；失败：0；未运行：0

## 字段汇总

| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |
| --- | --- | ---: | --- | --- |
| `_` | `ignore` | 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 18, 18, 19, 19, 20, 20, 21, 21, 22, 22, 23, 23, 24, 24, 25, 25, 26, 26, 27, 27, 28, 28, 29, 29, 30, 30, 31, 31, 32, 32, 33, 33, 34, 34, 35, 35, 36, 36, 37, 37, 38, 38, 39, 39, 40, 40, 41, 41, 42, 42, 43, 43, 44, 44, 45, 45, 46, 46, 47, 47, 48, 48, 49, 49, 50, 50, 51, 51, 52, 52, 53, 53 | {} | 否 |
| `access_ip` | `ip` | 10, 11, 12, 13, 14, 15, 16, 17 | 11.0.27.5 | 是 |
| `alarmDesc` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 奇安信天眼流量传感器上报【普通远控木马活动事件】告警，10.95.209.18与IOC(dip:dport:101.201.209.38:443) 共发生 $告警发生次数$ 次网络通信；奇安信天眼流量传感器上报170.33.13.117:80存在$告警发生次数$次【发现敏感目录/文件探测行为】告警；奇安信天眼流量传感器上报170.33.13.117:80存在$告警发生次数$次【敏感信息扫描(机器学习)】告警 | 是 |
| `alarmType` | `digit` | 10, 11, 12, 13, 14, 15, 16, 17 | 1 | 否 |
| `appName` | `chars` | 28, 32, 34, 35 | [] | 是 |
| `attCk` | `chars` | 14, 15, 16, 17, 18, 19, 20, 22, 23, 25, 26, 27, 29, 38, 39, 41, 43, 44, 47, 49, 50, 51, 52 | T1587.001；T1190；T1587.004 | 是 |
| `attackResult` | `chars` | 1, 2, 3, 4, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 23, 25, 26, 27, 29, 30, 31, 33, 36, 38, 39, 41, 43, 44, 45, 47, 48, 49, 50, 51, 52, 53 | 企图；成功；1 | 是 |
| `attacker/flow_td_attack[0]` | `chars` | 16, 17 | attacker_ip | 否 |
| `attacker/flow_td_ioc[0]` | `chars` | 10, 11 | attacker_ip | 否 |
| `attacker/flow_td_webattack[0]` | `chars` | 12, 13 | attacker_ip | 否 |
| `attacker/skyeye_platform_sensor_alarm[0]` | `chars` | 14, 15 | attacker_ip | 否 |
| `attackerContent` | `chars, {'array': 'chars'}` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | [{"meta":"chars","name":"attackerContent/[0]","value":{"Chars":"10.82.0.70"}}]；[{"meta":"chars","name":"attackerContent/[0]","value":{"Chars":"10.86.10.191"}}]；[{"meta":"chars","name":"attackerContent/[0]","value":{"Chars":"10.218.43.77"}}] | 是 |
| `attackerIp[0]` | `ip` | 10, 11, 12, 13, 14, 15, 16, 17 | 11.0.27.5 | 否 |
| `attentionValue` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 目的IP : 11.0.9.62；目的IP : 11.1.64.218；URI资源 : / | 是 |
| `attentionValue/源IP[0]` | `chars` | 10, 11, 14, 15 | 11.0.27.5 | 否 |
| `attentionValue/目的IP[0]` | `chars` | 12, 13, 16, 17 | 11.0.27.5 | 否 |
| `authType` | `chars` | 40 | [auth_local_pass\|auth_hid\|auth_emm] | 是 |
| `batch_no` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 15@5777692 | 否 |
| `calcDomain` | `digit` | 10, 11, 12, 13, 14, 15, 16, 17 | -1 | 否 |
| `clientType` | `chars` | 40 | [ANDROID] | 是 |
| `collect_time` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 2026-09-02 18:22:42.258162937；2026-09-02 18:22:42.258553732；2026-09-02 18:22:42.257141328 | 否 |
| `collect_time_date` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 20260902 | 否 |
| `collect_time_hour` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 2026090218 | 否 |
| `commDirection` | `chars` | 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 内到内；内到外；未知 | 是 |
| `commDirection[0]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 内到外 | 否 |
| `compromiseState` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17, 30, 31, 33, 45 | true；false；已失陷 | 是 |
| `confidence` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 中；高；3 | 是 |
| `ctype` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 0 | 否 |
| `devIp` | `chars` | 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 10.9.65.108；10.9.65.98；10.9.65.57 | 是 |
| `dipGeo` | `chars` | 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | {"11.1.68.18":{"continent_name":"北美洲","city_name":"哥伦布","latitude":"39.96120071411133","country_name":"美国","county_name":"","longitude":"-82.9988021850586","province_name":"俄亥俄州"}}；{}；{"11.8.10.71":{"continent_name":"北美洲","city_name":"哥伦布","latitude":"39.96120071411133","country_name":"美国","county_name":"","longitude":"-82.9988021850586","province_name":"俄亥俄州"}} | 是 |
| `dipGeo/101.201.209.38/city_name` | `chars` | 10, 11, 14 | 北京市 | 否 |
| `dipGeo/101.201.209.38/continent_name` | `chars` | 10, 11, 14 | 亚洲 | 否 |
| `dipGeo/101.201.209.38/country_name` | `chars` | 10, 11, 14 | 中国 | 否 |
| `dipGeo/101.201.209.38/county_name` | `chars` | 10, 11, 14 |  | 否 |
| `dipGeo/101.201.209.38/latitude` | `chars` | 10, 11, 14 | 39.902801513671875 | 否 |
| `dipGeo/101.201.209.38/longitude` | `chars` | 10, 11, 14 | 116.4010009765625 | 否 |
| `dipGeo/101.201.209.38/province_name` | `chars` | 10, 11, 14 | 北京市 | 否 |
| `dipGeo/170.33.13.117/city_name` | `chars` | 12, 13, 15 | 新加坡 | 否 |
| `dipGeo/170.33.13.117/continent_name` | `chars` | 12, 13, 15 | 亚洲 | 否 |
| `dipGeo/170.33.13.117/country_name` | `chars` | 12, 13, 15 | 新加坡 | 否 |
| `dipGeo/170.33.13.117/county_name` | `chars` | 12, 13, 15 |  | 否 |
| `dipGeo/170.33.13.117/latitude` | `chars` | 12, 13, 15 | 1.2865300178527832 | 否 |
| `dipGeo/170.33.13.117/longitude` | `chars` | 12, 13, 15 | 103.85399627685547 | 否 |
| `dipGeo/170.33.13.117/province_name` | `chars` | 12, 13, 15 | 新加坡 | 否 |
| `dipGeo/36.111.137.195/city_name` | `chars` | 16, 17 | 呼和浩特市 | 否 |
| `dipGeo/36.111.137.195/continent_name` | `chars` | 16, 17 | 亚洲 | 否 |
| `dipGeo/36.111.137.195/country_name` | `chars` | 16, 17 | 中国 | 否 |
| `dipGeo/36.111.137.195/county_name` | `chars` | 16, 17 |  | 否 |
| `dipGeo/36.111.137.195/latitude` | `chars` | 16, 17 | 40.8213005065918 | 否 |
| `dipGeo/36.111.137.195/longitude` | `chars` | 16, 17 | 111.64700317382812 | 否 |
| `dipGeo/36.111.137.195/province_name` | `chars` | 16, 17 | 内蒙古自治区 | 否 |
| `displayAndJumpLink/attackerContent[0]/field` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | attacker_ip | 否 |
| `displayAndJumpLink/attackerContent[0]/source` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | flow_td_ioc；flow_td_webattack；skyeye_platform_sensor_alarm | 否 |
| `displayAndJumpLink/attackerContent[0]/value[0]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 101.201.209.38；10.95.14.188；10.95.14.141 | 否 |
| `displayAndJumpLink/victimContent[0]/field` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | victim_ip | 否 |
| `displayAndJumpLink/victimContent[0]/source` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | flow_td_ioc；flow_td_webattack；skyeye_platform_sensor_alarm | 否 |
| `displayAndJumpLink/victimContent[0]/value[0]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 10.95.209.18；170.33.13.117；36.111.137.195 | 否 |
| `disposeState` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 1；待处置 | 是 |
| `domain` | `chars, {'array': 'auto'}, {'array': 'chars'}` | 1, 2, 3, 4, 5, 6, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24, 25, 26, 27, 29, 30, 31, 33, 37, 38, 39, 41, 42, 43, 44, 45, 46, 47, 49, 50, 51, 52 | ifisp.hnrcc.bank:8008；11.1.64.218:28080；10.218.10.101 | 是 |
| `domainId` | `{'array': 'digit'}` | 10, 11, 12, 13, 14, 15, 16, 17 | [{"meta":"digit","name":"domainId","value":{"Digit":-1}}] | 是 |
| `dport` | `{'array': 'digit'}` | 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 32, 34, 35, 36, 37, 38, 39, 41, 42, 43, 44, 46, 47, 48, 49, 50, 51, 52, 53 | [{"meta":"digit","name":"dport/[0]","value":{"Digit":80}}]；[{"meta":"digit","name":"dport/[0]","value":{"Digit":27017}}]；[{"meta":"digit","name":"dport/[0]","value":{"Digit":9090}}] | 是 |
| `dstIp` | `ip, {'array': 'chars'}` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | [{"meta":"chars","name":"dstIp/[0]","value":{"Chars":"11.0.9.62"}}]；[{"meta":"chars","name":"dstIp/[0]","value":{"Chars":"11.1.64.218"}}]；[{"meta":"chars","name":"dstIp/[0]","value":{"Chars":"10.218.10.101"}}] | 是 |
| `dstUser` | `chars` | 40 | [] | 是 |
| `eventType` | `chars` | 40 | [login] | 是 |
| `extraFields/alarmExtendFieldsStrategyFields[0]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | ioc；domain；attackerContent | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[10]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | killchain；sport；hostIp | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[11]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | attackerContent；dport；filePath | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[12]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | hostName；commDirection；fileMd5 | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[13]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | hostIp；cnnvd；devIp | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[14]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | fileMd5；cve；devName | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[15]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | fileSha256；httpXff；devVendor | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[16]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | fileSha1；devIp；compromiseState | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[17]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | devIp；devName；sport | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[18]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | devName；devVendor；smac | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[19]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | sport；cdnIp；dport | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[1]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | attCk；attackerContent | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[20]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | smac；cdnVendor；dmac | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[21]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | dport；uriPath；appProtocol | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[22]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | dmac；httpMethod；hostName | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[23]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | transProtocol；httpParameter；malwarePath | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[24]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | appProtocol；httpUserAgent；devRuleId | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[25]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | iocReleaseTime；httpRspCode；devRuleName | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[26]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | iocUpdateTime；appProtocol；fileCtime | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[27]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | dnsARecord；httpSessionId；hostOsName | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[28]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | processName；devRuleId；devDisposalAction | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[29]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | devRuleName；fileHash | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[2]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | iocType；victimContent | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[30]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | devVendor；vulnName；hashType | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[31]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | isSinkhole；devDisposalAction；protocol | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[32]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | fileHash；vulnDesc；ruleId | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[33]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | hashType；vulnHarm；ruleName | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[34]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | protocol；ruleId；fileSha1 | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[35]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | ruleName；fileSha256 | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[36]` | `chars` | 10, 11, 14 | image | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[37]` | `chars` | 10, 11, 14 | dnsAddr | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[3]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | maliciousFamily；attackResult | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[4]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | attackResult；compromiseState；killchain | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[5]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | compromiseState；attCk；srcIp | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[6]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | victimContent；killchain；dstIp | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[7]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | srcIp；uri；commDirection | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[8]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | dstIp；srcIp；malwareName | 否 |
| `extraFields/alarmExtendFieldsStrategyFields[9]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | commDirection；dstIp；fileName | 否 |
| `extraFields/alarmExtendFieldsStrategyName[0]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 预置-IOC告警扩展属性策略；预置-WEB安全告警扩展属性策略；预置-恶意文件告警扩展属性策略 | 否 |
| `extraFields/alarmExtendFieldsStrategyUUID[0]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 5f281882-1b45-4333-8ab0-8df45d04a453；988eff14-4619-409b-9c38-3f6d815e7f69；fcf4c253-2fa1-41fe-b6d7-112982efd050 | 否 |
| `extraFields/appProtocol[0]` | `chars` | 15, 16, 17 | HTTP；UNKNOW | 否 |
| `extraFields/devName[0]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 天眼流量传感器；奇安信网神新一代威胁感知系统 | 否 |
| `extraFields/devRuleId[0]` | `chars` | 12, 13, 15, 16, 17 | 268568511；268569450；20215 | 否 |
| `extraFields/devRuleName[0]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 普通远控木马活动事件；发现敏感目录/文件探测行为；敏感信息扫描(机器学习) | 否 |
| `extraFields/devVendor[0]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 奇安信 | 否 |
| `extraFields/dmac[0]` | `chars` | 10, 11, 14, 16, 17 | cc:d8:1f:44:38:48；5c:c9:99:bd:68:93 | 否 |
| `extraFields/dport[0]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 443；80；17854 | 否 |
| `extraFields/fileHash[0]` | `chars` | 14 | file_hash | 否 |
| `extraFields/hashType[0]` | `chars` | 14 | MD5 | 否 |
| `extraFields/httpMethod[0]` | `chars` | 12, 13 | GET | 否 |
| `extraFields/httpRspCode[0]` | `chars` | 12, 13, 15 | 503 | 否 |
| `extraFields/httpUserAgent[0]` | `chars` | 12 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.5481.38 Safari/537.36 | 否 |
| `extraFields/iocReleaseTime[0]` | `chars` | 10, 11 | 1788333618000 | 否 |
| `extraFields/isSinkhole[0]` | `chars` | 10, 11 | false | 否 |
| `extraFields/maliciousFamily[0]` | `chars` | 10, 11, 14 | Generic Trojan | 否 |
| `extraFields/ruleName[0]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 普通远控木马活动事件；发现敏感目录/文件探测行为；敏感信息扫描(机器学习) | 否 |
| `extraFields/smac[0]` | `chars` | 10, 11, 14, 16, 17 | 00:50:56:81:e3:8c；00:0c:29:2f:93:bb | 否 |
| `extraFields/sport[0]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 8857；36127；34738 | 否 |
| `extraFields/uriPath[0]` | `chars` | 12, 13 | /old/swagger.json；/WEB-INF/web.xml | 否 |
| `extraFields/uri[0]` | `chars` | 12, 13, 15 | /old/swagger.json；/WEB-INF/web.xml | 否 |
| `extraFields/vulnName[0]` | `chars` | 12, 13 | 发现敏感目录/文件探测行为；敏感信息扫描(机器学习) | 否 |
| `fileHash` | `chars` | 30, 31, 33, 45 | [] | 是 |
| `hashType` | `chars` | 30, 31, 33, 45 | [] | 是 |
| `ioc` | `chars` | 10, 11, 14, 30, 31, 33, 45 | 101.201.209.38:443；xred.mooo.com；a-gwas-01.dyndns.org | 是 |
| `iocType` | `chars` | 10, 11, 14, 30, 31, 33, 45 | dip:dport；域名 | 是 |
| `ipDirection/10.95.14.141[0]` | `chars` | 16, 17 | 11.0.27.5 | 否 |
| `ipDirection/10.95.14.188[0]` | `chars` | 12, 13, 15 | 11.0.27.5 | 否 |
| `ipDirection/10.95.209.18[0]` | `chars` | 10, 11, 14 | 11.0.27.5 | 否 |
| `ipGeo` | `chars` | 18, 19, 20, 23, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 37, 38, 39, 40, 41, 42, 44, 45, 46, 47, 48, 49, 50, 52, 53 | 美国, 俄亥俄州, 哥伦布, 北美洲；美国, 亚洲, 上海市, 俄亥俄州, 中国, 哥伦布, 北美洲；美国, 亚洲, 俄亥俄州, 广东省, 中国, 哥伦布, 北美洲, 广州市 | 是 |
| `ipGeo[0]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 亚洲 | 否 |
| `ipGeo[1]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 保留IP；呼和浩特市 | 否 |
| `ipGeo[2]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 中国；新加坡；保留IP | 否 |
| `ipGeo[3]` | `chars` | 10, 11, 14, 16, 17 | 北京市；内蒙古自治区 | 否 |
| `ipGeo[4]` | `chars` | 16, 17 | 中国 | 否 |
| `isFromExternal` | `bool` | 10, 11, 12, 13, 14, 15, 16, 17 | True | 否 |
| `isNeedMerge` | `digit` | 10, 11, 12, 13, 14, 15, 16, 17 | 10 | 否 |
| `killchain` | `chars` | 1, 3, 4, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 23, 25, 26, 27, 29, 30, 31, 33, 36, 38, 41, 43, 45, 48, 50, 51, 52, 53 | 突防利用；侦查跟踪；6 | 是 |
| `latestTimestamp` | `time` | 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 2024-12-18T15:56:52；2024-12-18T15:56:35；2024-12-18T15:56:56 | 是 |
| `logEndTime` | `digit` | 10, 11, 12, 13, 14, 15, 16, 17 | 1788344473000；1788344470000；1788344481000 | 是 |
| `logStartTime` | `digit` | 10, 11, 12, 13, 14, 15, 16, 17 | 1788344473000；1788344470000；1788344481000 | 是 |
| `maliciousFamily` | `chars` | 30, 31, 33, 45 | AsyncRAT；Injecto；Virtob | 是 |
| `mergeKey` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | e9762f36d08a471155d7bcfbf39e1cd2；42cbec74461f68614726e472bf586c8f；a4c13707d572acd562727702170f9031 | 否 |
| `name` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | Apache Shiro RememberMe反序列化漏洞；弱口令登录；目录列表泄露 | 是 |
| `occurDays` | `chars, digit` | 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 2；0；1 | 是 |
| `occur_time` | `time` | 10, 11, 12, 13, 14, 15, 16, 17 | 2026-09-02T10:22:42.258；2026-09-02T10:22:42.257；2026-09-02T10:22:36.190 | 是 |
| `operateAdvice` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 1. 建立异常事件人工上报途径，以及时发现异常情况，如疑似钓鱼邮件、可疑文件、机器卡顿等；</br>2. 定期向员工宣贯安全意识，如谨慎点击或上报来源不明的邮件链接、谨慎打开或上报来源不明的邮件附件，防止社工钓鱼；</br>3. 禁止访问黄赌毒网站，防止挂马攻击；</br>4. 禁止从软件下载站点下载软件安装包，防止投毒攻击；</br>5. 下班关闭办公机…；1. 重点监测业务系统所用服务器、中间件、代码框架的漏洞通告，及时升级打补丁，可订阅奇安信漏洞情报（https://ti.qianxin.com/）；</br>2. 定期更新安全设备规则库及防护策略，提升设备检测能力；</br>3. 定期对业务系统进行漏洞扫描，提前发现已知漏洞并对其进行修复。</br>； | 否 |
| `payload/downPayload` | `chars` | 16, 17 |  | 否 |
| `payload/httpReqBody` | `chars` | 12, 13, 14, 15 |  | 否 |
| `payload/httpReqHeader` | `chars` | 12, 13, 14, 15 | GET /old/swagger.json HTTP/1.1\r\nHost: 170.33.13.117\r\nUser-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.5481.38 Safari/5…；GET /WEB-INF/web.xml HTTP/1.1\r\nUser-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.5481.38 Safari/537.36\r\nAccept-Encoding…； | 否 |
| `payload/httpRspBody` | `chars` | 12, 13, 14, 15 | <html><body><b>Http/1.1 Service Unavailable</b></body> </html>； | 否 |
| `payload/httpRspHeader` | `chars` | 12, 13, 14, 15 | HTTP/1.1 503 Service Unavailable\r\nContent-Length: 62\r\nConnection: close\r\nCache-Control: no-cache,no-store\r\nPragma: no-cache\r\n\r\n； | 否 |
| `payload/packetData` | `chars` | 10, 11, 14, 15, 16, 17 | ..\u001fD8HPV.㌁f\bE(\"\u0004@\u0006.j\n_.\u0012e..&\".\u0001...\".g..\u001bP\u0010..s.；..\u001fD8HPV.㌁f\bE( .@\u0006ȭ\n_.\u0012e..&.\u001f\u0001..kY&.\u00146.P\u0010...\u0004；..\u001fD8HPV.㌁f\bE(\u001b.@\u0006͕\n_.\u0012e..&`)\u0001.f.......P\u0010..e. | 否 |
| `payload/upPayload` | `chars` | 16, 17 |  | 否 |
| `protocol` | `chars` | 28, 30, 31, 32, 33, 34, 35, 45 | ssl；DNS；http | 是 |
| `proxyIp` | `chars` | 40 | [] | 是 |
| `relevantAssetsGroup` | `chars` | 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 29, 32, 36, 37, 38, 39, 40, 41, 42, 43, 44, 46, 47, 48, 49, 50, 51, 53 | 互联网业务区, 已删除, 湖南省联社；未分配资产组, 已删除, 运维管理区, 湖南省联社；互联网业务区, 已删除, 湖南省联社, 运维管理区 | 是 |
| `relevantAssetsName` | `chars` | 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 29, 32, 36, 37, 38, 39, 40, 41, 42, 43, 44, 46, 47, 48, 49, 50, 51, 53 | 衡阳农商行快贷系统；全流量分析流量探针1, 10.9.61.42-mongodb-27017, 10.9.61.44-mongodb-27017；福祥到家移动银行系统, 天清Web应用网关（WAF1） | 是 |
| `relevantLogsId/flow_td_attack[0]/occurTime` | `digit` | 16, 17 | 1788344458000；1788344453000 | 否 |
| `relevantLogsId/flow_td_attack[0]/uuid` | `chars` | 16, 17 | 758139081a2c44978493f8bd06b60b00；328af2417eac471eb30601aa2da4bc72 | 否 |
| `relevantLogsId/flow_td_ioc[0]/occurTime` | `digit` | 10, 11 | 1788344473000；1788344470000 | 否 |
| `relevantLogsId/flow_td_ioc[0]/uuid` | `chars` | 10, 11 | 6707d293e78c4e98941a0c8511317b82；8690d574a1e54b53b5dc109803234f4b | 否 |
| `relevantLogsId/flow_td_webattack[0]/occurTime` | `digit` | 12, 13 | 1788344481000；1788344476000 | 否 |
| `relevantLogsId/flow_td_webattack[0]/uuid` | `chars` | 12, 13 | 71ce00b45445494b9c13f406d820bc41；810173f9b6e84f76be598abad934f206 | 否 |
| `relevantLogsId/skyeye_platform_sensor_alarm[0]/occurTime` | `digit` | 14, 15 | 1788344458000；1788344476000 | 否 |
| `relevantLogsId/skyeye_platform_sensor_alarm[0]/uuid` | `chars` | 14, 15 | a86d7fa8c18d43f3b01ea041ee10b569；d2406fa6281b4b7f95e8d9f779a10918 | 否 |
| `relevantLogsNum` | `digit` | 10, 11, 12, 13, 14, 15, 16, 17 | 1 | 否 |
| `relevantLogsType` | `chars` | 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 天堤网页漏洞利用日志；天堤网络攻击告警日志；Web入侵事件日志 | 是 |
| `relevantLogsType[0]` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | flow_td_ioc；flow_td_webattack；skyeye_platform_sensor_alarm | 否 |
| `relevantNetworkSegment/10.95.14.141` | `digit` | 16, 17 | -2 | 否 |
| `relevantNetworkSegment/10.95.14.188` | `digit` | 12, 13, 15 | -2 | 否 |
| `relevantNetworkSegment/10.95.15.102` | `digit` | 12, 13, 16, 17 | -2 | 否 |
| `relevantNetworkSegment/10.95.16.2` | `digit` | 14, 15 | -2 | 否 |
| `relevantNetworkSegment/10.95.17.6` | `digit` | 10, 11 | -2 | 否 |
| `relevantNetworkSegment/10.95.209.18` | `digit` | 10, 11, 14 | -2 | 否 |
| `relevantNetworkSegmentId` | `chars` | 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 衡阳市中心办公网, 互联网业务区, 运维管理区；运维管理区, 默认私网网段；互联网业务区, 运维管理区 | 是 |
| `relevantNetworkSegmentId[0]` | `digit` | 10, 11, 12, 13, 14, 15, 16, 17 | -2 | 否 |
| `relevantRuleId` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | dcbd0462-4b2b-4003-b952-fdd34aeaab3f；0a94d36a-5c7e-439e-8fce-08e8c213d8ea；0862f5ae-d906-4336-931b-7be358dd0905 | 否 |
| `relevantRuleName` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 预置-远控木马IOC命中事件；预置-网络探针检测到信息泄露事件；预置-天眼分析平台远控木马事件 | 是 |
| `resourceName` | `chars` | 40 | [] | 是 |
| `resourceType` | `chars` | 40 | [] | 是 |
| `ruleCategoryId` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | cccfe07f-802d-4510-9b53-388faf6533d9；376b269e-ac3a-4759-9752-f2b30cb54d58；e3ec94c7-2bdc-49d0-8957-cef7a89696da | 否 |
| `ruleCategoryName` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 代码执行；弱口令；配置不当/错误 | 是 |
| `ruleId` | `{'array': 'chars'}` | 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 32, 34, 35, 36, 37, 38, 39, 41, 42, 43, 44, 46, 47, 48, 49, 50, 51, 52, 53 | [{"meta":"chars","name":"ruleId/[0]","value":{"Chars":"1335"}}]；[{"meta":"chars","name":"ruleId/[0]","value":{"Chars":"11724"}}]；[{"meta":"chars","name":"ruleId/[0]","value":{"Chars":"310189"}}] | 是 |
| `ruleName` | `chars` | 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 29, 30, 31, 33, 36, 37, 38, 39, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | SQL注入攻击；SQL注入攻击_SLEEP休眠函数注入；MSSQL Waitfor语句SQL注入攻击 | 是 |
| `seq` | `chars` | 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 12936305；12936302；12936312 | 是 |
| `servicecode` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 24662848ce84d865ee93b18d1e7e28d941bfa795858840ab330dea2a8c9e115d | 否 |
| `severity` | `chars, digit` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 高危；中危；3 | 是 |
| `sipGeo` | `chars` | 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | {}；{"11.19.42.140":{"continent_name":"北美洲","city_name":"哥伦布","latitude":"39.96120071411133","country_name":"美国","county_name":"","longitude":"-82.9988021850586","province_name":"俄亥俄州…；{"11.2.8.35":{"continent_name":"北美洲","city_name":"哥伦布","latitude":"39.96120071411133","country_name":"美国","county_name":"","longitude":"-82.9988021850586","province_name":"俄亥俄州"}} | 是 |
| `sipGeo/10.95.14.141/city_name` | `chars` | 16, 17 |  | 否 |
| `sipGeo/10.95.14.141/continent_name` | `chars` | 16, 17 | 保留IP | 否 |
| `sipGeo/10.95.14.141/country_name` | `chars` | 16, 17 |  | 否 |
| `sipGeo/10.95.14.141/county_name` | `chars` | 16, 17 |  | 否 |
| `sipGeo/10.95.14.141/latitude` | `chars` | 16, 17 | 0.0 | 否 |
| `sipGeo/10.95.14.141/longitude` | `chars` | 16, 17 | 0.0 | 否 |
| `sipGeo/10.95.14.141/province_name` | `chars` | 16, 17 |  | 否 |
| `sipGeo/10.95.14.188/city_name` | `chars` | 12, 13, 15 |  | 否 |
| `sipGeo/10.95.14.188/continent_name` | `chars` | 12, 13, 15 | 保留IP | 否 |
| `sipGeo/10.95.14.188/country_name` | `chars` | 12, 13, 15 |  | 否 |
| `sipGeo/10.95.14.188/county_name` | `chars` | 12, 13, 15 |  | 否 |
| `sipGeo/10.95.14.188/latitude` | `chars` | 12, 13, 15 | 0.0 | 否 |
| `sipGeo/10.95.14.188/longitude` | `chars` | 12, 13, 15 | 0.0 | 否 |
| `sipGeo/10.95.14.188/province_name` | `chars` | 12, 13, 15 |  | 否 |
| `sipGeo/10.95.209.18/city_name` | `chars` | 10, 11, 14 |  | 否 |
| `sipGeo/10.95.209.18/continent_name` | `chars` | 10, 11, 14 | 保留IP | 否 |
| `sipGeo/10.95.209.18/country_name` | `chars` | 10, 11, 14 |  | 否 |
| `sipGeo/10.95.209.18/county_name` | `chars` | 10, 11, 14 |  | 否 |
| `sipGeo/10.95.209.18/latitude` | `chars` | 10, 11, 14 | 0.0 | 否 |
| `sipGeo/10.95.209.18/longitude` | `chars` | 10, 11, 14 | 0.0 | 否 |
| `sipGeo/10.95.209.18/province_name` | `chars` | 10, 11, 14 |  | 否 |
| `sn` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 6F8D82712128B8EA | 是 |
| `solution` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 对域名类IOC，需要在域名解析日志中查看解析到的A记录，若无A记录则说明外联不成功；若有A记录则需要根据A记录IP在TCP流量日志中查询有通信记录的源IP，并对这些源IP进行深入的调查分析，以确认是否为已失陷主机。对IP类IOC，需要在TCP流量日志中查询有通信记录的源IP，并对这些源IP进行深入的调查分析，以确认是否为已失陷主机。\n来自奇安信天眼流量传…；信息泄露事件必然有响应信息，根据告警中的响应数据判断是否真的已有信息被泄露。对已确定存在的漏洞，需要向业务系统提交漏洞修复单，并跟进漏洞的修复过程直到漏洞已修复。\n来自奇安信天眼流量传感器的告警描述为: 攻击者正在探测服务器上是否存在敏感名称的目录。如/admin、/conf、/backup、/db等这些目录中有可能包含了大量的敏感文件和脚本，如服务器的…；信息泄露事件必然有响应信息，根据告警中的响应数据判断是否真的已有信息被泄露。对已确定存在的漏洞，需要向业务系统提交漏洞修复单，并跟进漏洞的修复过程直到漏洞已修复。\n来自奇安信天眼流量传感器的告警描述为: 发现正在探测敏感信息文件，敏感的文件包括数据库文件、整站压缩文件、服务器或框架重要的配置文件、日志文件、压缩文件等。，处置建议为: 请确认服务器是否存在… | 是 |
| `source` | `chars, digit` | 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 0；关联规则 | 是 |
| `source_log_id` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 207b443655fb4df2bf281fb121da4dae；17a8d2ed3f1f4870b367735e3bcb0fa2；4b8d855452b64a15b5c88084690d57f8 | 是 |
| `source_log_type` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | ngsoc_alert_info | 否 |
| `source_uuid` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 90ccc8c1-767a-4268-a49a-ca6adf39e70c；fdf954e3-fa6e-42a3-ac09-8e9d6c5c36c5；c4d198b9-262b-49f0-81d3-3ecb694ecada | 是 |
| `sport` | `{'array': 'digit'}` | 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 32, 34, 35, 36, 37, 38, 39, 41, 42, 43, 44, 46, 47, 48, 49, 50, 51, 52, 53 | [{"meta":"digit","name":"sport/[0]","value":{"Digit":51518}},{"meta":"digit","name":"sport/[1]","value":{"Digit":51504}},{"meta":"digit","name":"sport/[2]","value":{"Digit":51492}…；[{"meta":"digit","name":"sport/[0]","value":{"Digit":51480}},{"meta":"digit","name":"sport/[1]","value":{"Digit":51468}},{"meta":"digit","name":"sport/[2]","value":{"Digit":51454}…；[{"meta":"digit","name":"sport/[0]","value":{"Digit":51572}},{"meta":"digit","name":"sport/[1]","value":{"Digit":51598}},{"meta":"digit","name":"sport/[2]","value":{"Digit":51586}… | 是 |
| `srcIp` | `ip, {'array': 'chars'}` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | [{"meta":"chars","name":"srcIp/[0]","value":{"Chars":"10.82.0.70"}}]；[{"meta":"chars","name":"srcIp/[0]","value":{"Chars":"10.86.10.191"}}]；[{"meta":"chars","name":"srcIp/[0]","value":{"Chars":"10.218.43.77"}}] | 是 |
| `srcUser` | `chars` | 40 | [] | 是 |
| `subUnitId` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | LOCAL | 否 |
| `symbol` | `symbol` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | qax.ngsoc: | 否 |
| `syslog_pri` | `digit` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 14 | 否 |
| `systype` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | alarm | 否 |
| `times` | `digit` | 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 18；14；17 | 是 |
| `timestamp` | `time` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 2026-09-02T10:00:49；2026-09-02T09:17:13；2026-09-02T08:33:14 | 是 |
| `triageResult` | `chars` | 10, 11, 12, 13, 14, 15, 16, 17 | 18305186-715e-4127-bb42-cfa47c421e4c | 否 |
| `update_time` | `time` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | 2026-09-02T14:37:53；2026-09-02T09:17:20；2026-09-02T09:17:17 | 是 |
| `uri` | `chars` | 18, 19, 20, 22, 23, 24, 25, 26, 27, 29, 37, 38, 39, 41, 42, 43, 44, 46, 47, 49, 50, 51, 52 | /login?url=http://hynsh-cloud.fullink.tech/"and(select*from(select/**/sleep(5))a/**/union/**/select+1)=", /login?url=http://hynsh-cloud.fullink.tech/'and(select*from(select/**/sle…；/login?url=http://hynsh-cloud.fullink.tech/"and sleep(5) and "1, /login?url=http://hynsh-cloud.fullink.tech/'and sleep(5) and '1, /login?url=http://hynsh-cloud.fullink.tech/ and s…；/login?url=http://hynsh-cloud.fullink.tech//**/and(select/**/1)>0/**/waitfor/**/delay'0:0:5'/**/, /login?url=http://hynsh-cloud.fullink.tech/"and(select/**/1)>0/**/waitfor/**/dela… | 是 |
| `url` | `chars, {'array': 'auto'}` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17 | [] | 是 |
| `userName` | `chars` | 40 | [秦锦] | 是 |
| `victim/flow_td_attack[0]` | `chars` | 16, 17 | victim_ip | 否 |
| `victim/flow_td_ioc[0]` | `chars` | 10, 11 | victim_ip | 否 |
| `victim/flow_td_webattack[0]` | `chars` | 12, 13 | victim_ip | 否 |
| `victim/skyeye_platform_sensor_alarm[0]` | `chars` | 14, 15 | victim_ip | 否 |
| `victimContent` | `chars, {'array': 'chars'}` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53 | [{"meta":"chars","name":"victimContent/[0]","value":{"Chars":"11.0.9.62"}}]；[{"meta":"chars","name":"victimContent/[0]","value":{"Chars":"11.1.64.218"}}]；[{"meta":"chars","name":"victimContent/[0]","value":{"Chars":"10.218.10.101"}}] | 是 |
| `victimIp[0]` | `ip` | 10, 11, 12, 13, 14, 15, 16, 17 | 11.0.27.5 | 否 |
| `whiteFlag` | `bool` | 10, 11, 12, 13, 14, 15, 16, 17 | False | 否 |

## WPL rule 字段声明

| rule | 捕获字段 |
| --- | --- |
| `ngsoc_alert_info` | `appName`, `attackResult`, `attackerContent`, `attentionValue`, `authType`, `clientType`, `compromiseState`, `confidence`, `creator`, `dipGeo`, `disposeState`, `disposeTime`, `dport`, `dstIp`, `dstUser`, `eventType`, `eventTypeCode`, `fileHash`, `fileMd5`, `fileName`, `hashType`, `hostName`, `killchain`, `latestTimestamp`, `malwareName`, `name`, `occurDays`, `processName`, `proxyIp`, `relevantRuleName`, `resourceName`, `resourceType`, `ruleCategoryName`, `ruleId`, `scheduleTaskName`, `seq`, `severity`, `sipGeo`, `source`, `sport`, `srcIp`, `srcUser`, `tags`, `ticketState`, `times`, `timestamp`, `userName`, `victimContent`, `virusName` |
| `ngsoc_threat_alert_send_dp2` | `access_ip`, `alarmDesc`, `attCk`, `attackResult`, `attackerContent`, `attackerIp`, `attentionValue`, `compromiseState`, `confidence`, `dipGeo`, `disposeState`, `domain`, `domainId`, `dstIp`, `extraFields`, `ioc`, `iocType`, `ipDirection`, `killchain`, `logEndTime`, `logStartTime`, `name`, `occur_time`, `ruleCategoryName`, `ruleId`, `ruleName`, `severity`, `sipGeo`, `sn`, `solution`, `source_log_id`, `source_uuid`, `srcIp`, `timestamp`, `url`, `victim`, `victimContent`, `victimIp` |

## 逐条解析状态

| 样本行 | 状态 | 字段数 | 错误 |
| ---: | --- | ---: | --- |
| 1 | `OK` | 19 |  |
| 2 | `OK` | 18 |  |
| 3 | `OK` | 19 |  |
| 4 | `OK` | 19 |  |
| 5 | `OK` | 17 |  |
| 6 | `OK` | 19 |  |
| 7 | `OK` | 18 |  |
| 8 | `OK` | 16 |  |
| 9 | `OK` | 18 |  |
| 10 | `OK` | 139 |  |
| 11 | `OK` | 139 |  |
| 12 | `OK` | 139 |  |
| 13 | `OK` | 138 |  |
| 14 | `OK` | 144 |  |
| 15 | `OK` | 138 |  |
| 16 | `OK` | 138 |  |
| 17 | `OK` | 138 |  |
| 18 | `OK` | 40 |  |
| 19 | `OK` | 40 |  |
| 20 | `OK` | 40 |  |
| 21 | `OK` | 36 |  |
| 22 | `OK` | 37 |  |
| 23 | `OK` | 40 |  |
| 24 | `OK` | 36 |  |
| 25 | `OK` | 40 |  |
| 26 | `OK` | 40 |  |
| 27 | `OK` | 40 |  |
| 28 | `OK` | 34 |  |
| 29 | `OK` | 40 |  |
| 30 | `OK` | 40 |  |
| 31 | `OK` | 40 |  |
| 32 | `OK` | 36 |  |
| 33 | `OK` | 40 |  |
| 34 | `OK` | 34 |  |
| 35 | `OK` | 34 |  |
| 36 | `OK` | 36 |  |
| 37 | `OK` | 37 |  |
| 38 | `OK` | 40 |  |
| 39 | `OK` | 39 |  |
| 40 | `OK` | 39 |  |
| 41 | `OK` | 40 |  |
| 42 | `OK` | 37 |  |
| 43 | `OK` | 39 |  |
| 44 | `OK` | 39 |  |
| 45 | `OK` | 40 |  |
| 46 | `OK` | 37 |  |
| 47 | `OK` | 39 |  |
| 48 | `OK` | 37 |  |
| 49 | `OK` | 39 |  |
| 50 | `OK` | 40 |  |
| 51 | `OK` | 39 |  |
| 52 | `OK` | 38 |  |
| 53 | `OK` | 37 |  |
