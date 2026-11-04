# WPL 解析字段汇总：`sxf_vpn`

> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。

- WPL：`models/wpl/sxf_vpn/parse.wpl`
- 样本：`data/in_dat/sxf_vpn/gen.dat`
- 样本 SHA-256：`c0737f6e43be780b2be9f7e5bdde0e39a452c0c0bba81a261641db56616bcc57`（用于保证重复生成结果可复核）
- 输入：17 条；逐条解析成功：17；失败：0；未运行：0

## 字段汇总

| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |
| --- | --- | ---: | --- | --- |
| `_` | `ignore` | 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13, 14, 14, 15, 15, 16, 16, 17, 17 | {} | 否 |
| `actionResult` | `chars` | 1, 3, 4, 5, 6, 11, 12, 13, 14, 16, 17 | success | 是 |
| `authMethods` | `chars` | 1, 3, 4, 5, 6, 11, 12, 13, 14, 16, 17 | ；auth_sms；auth_local_pass\|auth_sms | 是 |
| `clientInfo/deviceID` | `chars` | 1, 3, 4, 5, 6, 11, 12, 13, 14, 16, 17 |  | 否 |
| `clientInfo/macAddr` | `chars` | 1, 3, 4, 5, 6, 11, 12, 13, 14, 16, 17 |  | 否 |
| `clientInfo/osType` | `chars` | 1, 3, 4, 5, 6, 11, 12, 13, 14, 16, 17 | WINDOWS；MAC | 否 |
| `clientInfo/vip` | `chars` | 1, 3, 4, 5, 6, 11, 12, 13, 14, 16, 17 | 11.0.27.5； | 否 |
| `client_ip` | `ip` | 1, 3, 4, 5, 6, 11, 12, 13, 14, 16, 17 | 11.0.27.5 | 是 |
| `deviceID` | `chars` | 2, 7, 8, 9, 10, 15 |  | 否 |
| `groupId` | `chars` | 1, 3, 4, 5, 6, 11, 12, 13, 14, 16, 17 | 1035；-100；1046 | 是 |
| `groupPath` | `chars` | 1, 3, 4, 5, 6, 11, 12, 13, 14, 16, 17 | /国有资产监管信息系统国有企业用户；/；/堡垒机NW+DMZ | 是 |
| `id` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17 | 25502369695；25502388389；25502125547 | 是 |
| `logLevel` | `chars` | 2, 7, 8, 9, 10, 15 | warn | 否 |
| `logSubType` | `chars` | 1, 3, 4, 5, 6, 11, 12, 13, 14, 16, 17 | logout；login | 是 |
| `module` | `chars` | 2, 7, 8, 9, 10, 15 | Dlan；SSL VPN | 否 |
| `msg` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17 | [accessIP: 116.233.233.235 virtualIP: 2.0.1.87] Log out successfully!；[Isakmp_Server]和网关[Sangfor_Azure]的第一阶段SA  协商失败,连接建立失败.；[accessIP: 123.139.134.179 virtualIP: 2.0.1.177] Log out successfully! | 否 |
| `msgid` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17 | 1888641；1888642；1358672 | 否 |
| `pri` | `ignore` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17 | {} | 否 |
| `rcip` | `chars` | 1, 3, 4, 5, 6, 11, 12, 13, 14, 16, 17 |  | 否 |
| `symbol` | `symbol` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17 | SVPN-USR；SVPN-SYSTEM | 否 |
| `time` | `time` | 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13, 14, 14, 15, 15, 16, 16, 17, 17 | 2026-09-02T17:55:24；2026-09-02T17:55:43；2026-09-02T17:56:19 | 是 |
| `timeStamp` | `digit` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17 | 1788342924；1788342943；1788342979 | 否 |
| `type` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17 | userlog；syslog | 否 |
| `user_name` | `chars` | 1, 3, 4, 5, 6, 11, 12, 13, 14, 16, 17 | gyzcxt006；VPN_zhanglg；VPN_liuqq | 是 |

## WPL rule 字段声明

| rule | 捕获字段 |
| --- | --- |
| `sslvpn_manage_log` | `time`, `time_timestamp` |
| `sslvpn_manager_log` | `time`, `time_timestamp` |
| `sslvpn_user_log` | `actionResult`, `authMethods`, `client_ip`, `groupId`, `groupPath`, `id`, `logSubType`, `time`, `time_timestamp`, `user_name` |

## 逐条解析状态

| 样本行 | 状态 | 字段数 | 错误 |
| ---: | --- | ---: | --- |
| 1 | `OK` | 23 |  |
| 2 | `OK` | 14 |  |
| 3 | `OK` | 23 |  |
| 4 | `OK` | 23 |  |
| 5 | `OK` | 23 |  |
| 6 | `OK` | 23 |  |
| 7 | `OK` | 14 |  |
| 8 | `OK` | 14 |  |
| 9 | `OK` | 14 |  |
| 10 | `OK` | 14 |  |
| 11 | `OK` | 23 |  |
| 12 | `OK` | 23 |  |
| 13 | `OK` | 23 |  |
| 14 | `OK` | 23 |  |
| 15 | `OK` | 14 |  |
| 16 | `OK` | 23 |  |
| 17 | `OK` | 23 |  |
