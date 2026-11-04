# WPL 解析字段汇总：`qax_firewall`

> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。

- WPL：`models/wpl/qax_firewall/parse.wpl`
- 样本：`data/in_dat/qax_firewall/gen.dat`
- 样本 SHA-256：`5fc00ae407d6599791db1cf5951d27dc1dad35256b935cc15e79979587298dee`（用于保证重复生成结果可复核）
- 输入：34 条；逐条解析成功：34；失败：0；未运行：0

## 字段汇总

| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |
| --- | --- | ---: | --- | --- |
| `_` | `ignore` | 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13, 13, 14, 14, 15, 15, 16, 16, 17, 17, 18, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 31, 32, 32, 33, 33, 34, 34 | {} | 否 |
| `accessApi` | `chars` | 7 | /3.0/authService/config | 是 |
| `access_time` | `time` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34 | 2026-09-02T16:55:13.733618；2026-09-02T14:54:54.694446；2026-09-02T14:13:13.405068 | 否 |
| `account` | `chars` | 2, 6 | root | 是 |
| `action` | `chars` | 3, 15, 18, 31, 32 | disconnect；permit | 是 |
| `alarmLevel` | `chars` | 9 | 低 | 是 |
| `alarmModule` | `chars` | 9 | 系统性能 | 是 |
| `alarmMsg` | `chars` | 9 | CPU使用率超过50% | 是 |
| `approver` | `chars` | 5 | admin | 是 |
| `chars` | `chars` | 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30 | r.default_value = 'F:\soft\DBeaver\';；r.description = '表示服务名连接时采用何种模型建立连接；默认0; 0: 依次选取列表中的不同节点建立连接，使得所有连接均匀地分布在各个节点上；1：选择列表中最前面的节点建立连接，只有当前节点无法建立连接时才会选择下一个节点进行连接。';；r.description = '调用getMoreResults接口是否关闭之前的结果集; 取值为jdbc标准接口java.sql.Statement中的 1:CLOSE_CURRENT_RESULT; 2:KEEP_CURRENT_RESULT; 3:CLOSE_ALL_RESULTS'; | 否 |
| `command` | `chars` | 3, 15, 16, 17, 18, 31, 32, 33, 34 | ls；select TYPEINFO.TYPE_NAME, TYPEINFO.DATA_TYPE, TYPEINFO.PRECISION, TYPEINFO.LITERAL_PREFIX, TYPEINFO.LITERAL_SUFFIX, TYPEINFO.CREATE_PARAMS, TYPEINFO.NULLABLE, TYPEINFO.CASE_SENSI…；CATEGORYLEVEL1,NULL CATEGORYLEVEL2,NULL CATEGORYLEVEL3,NULL CATEGORYLEVEL4,NULL CATEGORYLEVEL5, | 是 |
| `content` | `chars` | 7, 12, 13, 14 | 登录系统后台，密码错误；system risk account:yabroot；session opened for user sysuser by(uid=0) | 是 |
| `cpu` | `chars` | 8 | 5.06 | 是 |
| `endTime` | `chars, time` | 2, 6 | 2026-09-02 11:00:00；2026-09-02T11:00:00 | 是 |
| `eventType` | `chars` | 13 | sshd | 是 |
| `exitTime` | `time` | 11 | 2026-09-02T11:00:00 | 是 |
| `filename` | `chars` | 4 | 文件 1 | 是 |
| `historySession` | `chars` | 6 | http://10.xxx.xxx.78:80/shareRecord.html?id=3MjBUfQ12URbyJgY7Lul2gp6P2MMOYL+8p1Hm | 是 |
| `ipStatus` | `chars` | 7 | 封停 | 是 |
| `joinTime` | `time` | 11 | 2026-09-02T11:00:00 | 是 |
| `logType` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 31, 32, 33, 34 | YAB_SYSTEM_LOGIN_LOG；YAB_RESOURCE_LOGIN_LOG；YAB_CMD_OPS_LOG | 是 |
| `logonType` | `chars` | 1 | Web | 是 |
| `mem` | `chars` | 8 | 61.84 | 是 |
| `middleType` | `chars` | 14 | redis | 是 |
| `msgType` | `chars` | 9 | 系统消息 | 是 |
| `operateModule` | `chars` | 10 | 系统 | 是 |
| `operation` | `chars` | 1, 4 | Logged in；Upload | 是 |
| `operationMsg` | `chars` | 10 | 更新授权 | 是 |
| `pri` | `ignore` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34 | {} | 否 |
| `prod_id` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 31, 32 | f73b12355cd64a4ea36d42ed9c4d1e4e；a4a1a7d27403424eae9fda6c6747c625；0f57bd2ad013418792758d929f4de6ef | 是 |
| `prod_ips` | `{'array': 'chars'}` | 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 31, 32 | [{"meta":"chars","name":"prod_ips/[0]","value":{"Chars":"10.xxx.xxx.127"}},{"meta":"chars","name":"prod_ips/[1]","value":{"Chars":"192.xxx.xxx.55"}}]；[{"meta":"chars","name":"prod_ips/[0]","value":{"Chars":"10.xxx.xxx.78"}},{"meta":"chars","name":"prod_ips/[1]","value":{"Chars":"10.xxx.xxx.90"}}]；[{"meta":"chars","name":"prod_ips/[0]","value":{"Chars":"1.1.1.1"}},{"meta":"chars","name":"prod_ips/[1]","value":{"Chars":"32.1.250.2"}},{"meta":"chars","name":"prod_ips/[2]","va… | 是 |
| `prod_name` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 31, 32 | 堡垒机 | 是 |
| `prod_version` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 31, 32 | 3.4.44.0；V3.4.44.0；V3.6.0.0 | 是 |
| `protocol` | `chars` | 2, 6, 15, 18, 31, 32 | SSH；DM | 是 |
| `read` | `chars` | 8 | 56681500 | 是 |
| `resource` | `chars` | 2, 3, 4, 5, 6, 15, 16, 17, 18, 31, 32, 33, 34 | 主机 1；主机1；DefaultRegion_Linux_10.xxx.xxx.78_22 | 是 |
| `result` | `chars` | 1, 4, 7, 10 | Success；已拦截 | 是 |
| `riskType` | `chars` | 12 | risk_user | 是 |
| `session_id` | `chars` | 15, 18, 31, 32 | 1588345；1588247；1597789 | 是 |
| `shareUser` | `chars` | 11 | admin | 是 |
| `size` | `chars` | 4 | 122.5KB | 是 |
| `souceIp` | `chars` | 7 | 192.xxx.xxx.20 | 是 |
| `sourceIP` | `chars` | 1, 2, 3, 4, 5, 6, 10, 15, 16, 17, 18, 31, 32, 33, 34 | 192.xxx.xxx.20；10.xxx.xxx.30；11.0.27.5 | 是 |
| `sourceIp` | `chars` | 11 | 192.xxx.xxx.20 | 是 |
| `startTime` | `time` | 2, 6 | 2026-09-02T11:00:00 | 是 |
| `symbol` | `ignore, symbol` | 19, 19, 20, 20, 21, 21, 22, 22, 23, 23, 24, 24, 25, 25, 26, 26, 27, 27, 28, 28, 29, 29, 30, 30 | 3212501；{} | 否 |
| `systemHardType` | `chars` | 9 | CPU | 是 |
| `targetIP` | `chars` | 2, 3, 4, 5, 6, 15, 16, 17, 18, 31, 32, 33, 34 | 192.xxx.xxx.40；10.xxx.xxx.78；11.0.27.5 | 是 |
| `threshold` | `chars` | 9 | 50 | 是 |
| `time` | `time` | 1, 3, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 17, 18, 31, 32, 33, 34 | 2026-09-02T11:00:00；2026-09-02T14:54:54；2026-09-02T14:13:13 | 是 |
| `user` | `chars` | 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 31, 32, 33, 34 | admin；abc；testUser | 是 |
| `write` | `chars` | 8 | 940099000 | 是 |

## WPL rule 字段声明

| rule | 捕获字段 |
| --- | --- |
| `bh_api_risk_log` | `accessApi`, `content`, `ipStatus`, `logType`, `prod_id`, `prod_ips`, `prod_version`, `result`, `souceIp`, `time`, `user` |
| `bh_command_operation_log` | `action`, `command`, `logType`, `prod_id`, `prod_ips`, `prod_name`, `prod_version`, `protocol`, `resource`, `session_id`, `sourceIP`, `targetIP`, `time`, `user` |
| `bh_file_operation_log` | `filename`, `logType`, `operation`, `prod_id`, `prod_ips`, `prod_name`, `prod_version`, `resource`, `result`, `size`, `sourceIP`, `sourcePath`, `targetIP`, `targetPath`, `time`, `user` |
| `bh_his_session_record_log` | `account`, `endTime`, `historySession`, `logType`, `prod_id`, `prod_ips`, `prod_name`, `prod_version`, `protocol`, `resource`, `sourceIP`, `startTime`, `targetIP`, `user` |
| `bh_host_risk_log` | `content`, `logType`, `prod_id`, `prod_ips`, `prod_name`, `prod_version`, `riskType`, `time`, `user` |
| `bh_middleware_log` | `content`, `logType`, `middleType`, `prod_id`, `prod_ips`, `prod_name`, `prod_version`, `time`, `user` |
| `bh_ops_audit_log` | `content`, `cpu`, `eventType`, `logType`, `mem`, `operateModule`, `operationMsg`, `prod_id`, `prod_ips`, `prod_name`, `prod_version`, `read`, `result`, `sourceIP`, `time`, `user`, `write` |
| `bh_resource_login_log` | `account`, `endTime`, `logType`, `prod_id`, `prod_ips`, `prod_name`, `prod_version`, `protocol`, `resource`, `sourceIP`, `startTime`, `targetIP`, `user` |
| `bh_session_share_log` | `exitTime`, `joinTime`, `logType`, `prod_id`, `prod_ips`, `prod_name`, `prod_version`, `shareUser`, `sourceIp`, `user` |
| `bh_system_login_log` | `logType`, `logonType`, `operation`, `prod_id`, `prod_ips`, `prod_name`, `prod_version`, `result`, `sourceIp`, `time`, `user` |
| `bh_system_status_alert` | `alarmLevel`, `alarmModule`, `alarmMsg`, `logType`, `msgType`, `prod_id`, `prod_ips`, `prod_name`, `prod_version`, `systemHardType`, `threshold`, `time`, `user` |
| `bh_two_person_authorization_log` | `approver`, `logType`, `prod_id`, `prod_ips`, `prod_name`, `prod_version`, `resource`, `sourceIP`, `targetIP`, `time`, `user` |
| `ignore` | （无命名捕获） |

## 逐条解析状态

| 样本行 | 状态 | 字段数 | 错误 |
| ---: | --- | ---: | --- |
| 1 | `OK` | 15 |  |
| 2 | `OK` | 16 |  |
| 3 | `OK` | 16 |  |
| 4 | `OK` | 18 |  |
| 5 | `OK` | 15 |  |
| 6 | `OK` | 18 |  |
| 7 | `OK` | 16 |  |
| 8 | `OK` | 14 |  |
| 9 | `OK` | 17 |  |
| 10 | `OK` | 15 |  |
| 11 | `OK` | 14 |  |
| 12 | `OK` | 13 |  |
| 13 | `OK` | 13 |  |
| 14 | `OK` | 13 |  |
| 15 | `OK` | 18 |  |
| 16 | `OK` | 11 |  |
| 17 | `OK` | 11 |  |
| 18 | `OK` | 18 |  |
| 19 | `OK` | 6 |  |
| 20 | `OK` | 6 |  |
| 21 | `OK` | 6 |  |
| 22 | `OK` | 6 |  |
| 23 | `OK` | 6 |  |
| 24 | `OK` | 6 |  |
| 25 | `OK` | 6 |  |
| 26 | `OK` | 6 |  |
| 27 | `OK` | 6 |  |
| 28 | `OK` | 6 |  |
| 29 | `OK` | 6 |  |
| 30 | `OK` | 6 |  |
| 31 | `OK` | 18 |  |
| 32 | `OK` | 18 |  |
| 33 | `OK` | 11 |  |
| 34 | `OK` | 11 |  |
