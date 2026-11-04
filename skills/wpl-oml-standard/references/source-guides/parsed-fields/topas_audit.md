# WPL 解析字段汇总：`topas_audit`

> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。

- WPL：`models/wpl/topas_audit/parse.wpl`
- 样本：`data/in_dat/topas_audit/gen.dat`
- 样本 SHA-256：`861a3a9759b9b79a5e47b88202610124b8d7adaf7542902f7a89242438063f58`（用于保证重复生成结果可复核）
- 输入：25 条；逐条解析成功：25；失败：0；未运行：0

## 字段汇总

| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |
| --- | --- | ---: | --- | --- |
| `dev_ip` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 11.0.27.5 | 是 |
| `dev_name` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | TopsecOS；Top | 是 |
| `dev_type` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 6；16 | 是 |
| `i_alarm_times` | `digit` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24 | 1 | 是 |
| `i_cip_attr_number` | `chars` | 17 | 33 | 是 |
| `i_cip_object` | `chars` | 17 | 2 | 是 |
| `i_cip_service` | `chars` | 17 | 76 | 是 |
| `i_currentbps` | `chars` | 10 | 0.224219 | 是 |
| `i_currentpps` | `chars` | 10 | 7 | 是 |
| `i_dip_city_id` | `chars` | 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | ；671088640；7899521612 | 是 |
| `i_dip_score` | `chars` | 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | ；0 | 是 |
| `i_dnp3_link_dest` | `chars` | 12 | 100 | 是 |
| `i_dnp3_link_sour` | `chars` | 12 | 9 | 是 |
| `i_dstip` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 11.0.27.5 | 是 |
| `i_dstport` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 445；20000；800 | 是 |
| `i_file_direct` | `chars` | 8 | 2 | 是 |
| `i_fins_command_code` | `chars` | 22 | 260 | 是 |
| `i_fins_service_id` | `chars` | 22 | 27 | 是 |
| `i_func` | `chars` | 20 | 1356 | 是 |
| `i_iec104_asdu_causetx_req` | `chars` | 15 | 5 | 是 |
| `i_iec104_asdu_typeid_req` | `chars` | 15 | 102 | 是 |
| `i_ipproto` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 6；17 | 是 |
| `i_linkage` | `chars` | 1 | 0 | 是 |
| `i_logtime` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 1788341220；1788350608；1788351113 | 是 |
| `i_method_code` | `chars` | 18 | 0 | 是 |
| `i_mms_service_type` | `chars` | 14 | 6 | 是 |
| `i_modbus_func_code` | `chars` | 11 | 42 | 是 |
| `i_npdu_mac` | `chars` | 23 | 114 | 是 |
| `i_npdu_net` | `chars` | 23 | 26001 | 是 |
| `i_pro_operation` | `chars` | 16 | 0 | 是 |
| `i_protocol_version` | `chars` | 20 | 3 | 是 |
| `i_request_func` | `chars` | 19 | 275 | 是 |
| `i_response_func` | `chars` | 19 | 431 | 是 |
| `i_rule_id` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 24772；3000001；600020 | 是 |
| `i_s7comm_func` | `chars` | 13 | 4 | 是 |
| `i_s7comm_szl_id` | `chars` | 13 | 0 | 是 |
| `i_sip_city_id` | `chars` | 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | ；335544320；1633487911 | 是 |
| `i_sip_score` | `chars` | 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | ；0 | 是 |
| `i_sound_light_alarm` | `chars` | 1, 2 | 1 | 是 |
| `i_srcip` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 11.0.27.5；；null | 是 |
| `i_srcport` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 65304；32295；27150 | 是 |
| `i_warninglevel` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 8；0；4 | 是 |
| `index` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 503 | 是 |
| `recorder` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | TAW | 是 |
| `s_account` | `chars` | 7 | yxltaw1@sina.com | 是 |
| `s_affected_service` | `chars` | 1 | 文件传输 | 是 |
| `s_alarm_subtype` | `chars` | 1, 3, 4, 5, 6, 7, 8, 9, 10 | 代码执行；flood；black_url | 是 |
| `s_alarm_type` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | attack；potenhazards_alarm；abnormal_flow | 是 |
| `s_apdu_service` | `chars` | 23 | i-Am(0) | 是 |
| `s_application` | `chars` | 1 | SMB | 是 |
| `s_attack_type` | `chars` | 1 | 其他 | 是 |
| `s_bvlc_function` | `chars` | 23 | Original-Broadcast-NPDU | 是 |
| `s_cla_address` | `chars` | 20 | 8395,8394 | 是 |
| `s_cve` | `chars` | 1 | 2017-0143 | 是 |
| `s_db_name` | `chars` | 2 | aabb | 是 |
| `s_db_retcode` | `chars` | 2 | 0 | 是 |
| `s_db_table_optype_1` | `chars` | 2 | select | 是 |
| `s_db_user` | `chars` | 2 | systemdb | 是 |
| `s_decm_command` | `chars` | 24 | 1829 | 是 |
| `s_decmasset_dstmac` | `chars` | 25 | 00:0c:29:e7:5d:67 | 是 |
| `s_decmasset_os` | `chars` | 25 |  | 是 |
| `s_decmasset_protocol_name` | `chars` | 25 | Profinet | 是 |
| `s_decmasset_vendor` | `chars` | 25 | VMware Inc. | 是 |
| `s_devid` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | c9c2da94-f768-11c0-bbd8-0d4869af8b；c9c2da94-f768-11c0-bbd8-6457e5efea0； | 是 |
| `s_dnp3_app_object` | `chars` | 12 | 8532737,8520195,8527873 | 是 |
| `s_domain` | `chars` | 6 | coco.miniast.com | 是 |
| `s_dstmac` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 00:90:0b:2b:e1:af；02:1a:c5:02:00:00；00:00:00:00:00:01 | 是 |
| `s_eid` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 22062317270103005556；22062320032900000008；22062320115301090743 | 是 |
| `s_file_context` | `chars` | 8 |  | 是 |
| `s_file_filename` | `chars` | 8 | 判决书_2.jpg | 是 |
| `s_file_inpath` | `chars` | 8 |  | 是 |
| `s_file_pcapname` | `chars` | 1, 4, 5, 6, 7 | ；22062320542603006645_1.pcap；22062320563803006664_1.pcap | 是 |
| `s_filename` | `chars` | 8 | 20050720-1812113600-989926572_判决书_2.jpg | 是 |
| `s_hostinfo_other` | `chars` | 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 |  | 是 |
| `s_hostinfo_user` | `chars` | 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | leisuoceshi@168.com；dnp3_user；user_aac | 是 |
| `s_iec104_asdu_causetx_res` | `chars` | 15 | 7 | 是 |
| `s_iec104_asdu_typeid_res` | `chars` | 15 | 103 | 是 |
| `s_interface` | `chars` | 3 |  | 是 |
| `s_interface_uuid` | `chars` | 18 | 13486d50482111d2a4943cb306c10000 | 是 |
| `s_ips_os` | `chars` | 1 | Windows | 是 |
| `s_method_code` | `chars` | 21 | 0.04 DELETE | 是 |
| `s_mms_objectName_domainId` | `chars` | 14 | PQSPQM1 | 是 |
| `s_mms_objectName_itemId` | `chars` | 14 | MMXU0$MX$VA | 是 |
| `s_modbus_coil_val` | `chars` | 11 | 0,1,0,0,0,0,0,1,0 | 是 |
| `s_modbus_reg_val` | `chars` | 11 | 0,0,0,0 | 是 |
| `s_npdu_type` | `chars` | 23 | Who-Is￾Router-To-Network | 是 |
| `s_plc_number` | `chars` | 24 | 00ff | 是 |
| `s_police_attack` | `chars` | 1 | 恶意软件 | 是 |
| `s_pop` | `chars` | 1 | 中 | 是 |
| `s_pro_addr` | `chars` | 16 | 1,8000,8001,8002,8003,8004,10001,10002,20001,20002,20003,20002,20003,1,8000,8001,8002,8003,8004,20002,20003,10001,10002,20001,20002,20003,1,8000,8001,8002,8003,8004,10001,10002,20… | 是 |
| `s_pro_block_type` | `chars` | 16 | 0101,0102,0102,0104,0104,0104,0103 | 是 |
| `s_protocol` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | SMB；DNP3； | 是 |
| `s_protocolgroup` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 标准协议；工 控 物 联 网； | 是 |
| `s_remark` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 勒索软件-Microsoft Windows SMB 渗透攻击(MS17-010)；潜在危害分析告警：在 1 秒中捕获到 1 个 事 件 [gk_1], 事 件 ID:22062320032801018347；Targa3攻击 | 是 |
| `s_request_param` | `chars` | 21 | &a | 是 |
| `s_s7comm_address` | `chars` | 13 | 1322050000d0,132702000500,1322050001e0,132211000000,132300000020,132300000000,132300000010,1325000000,1321230000b7,1321220000b7, | 是 |
| `s_s7comm_cla_pi_server` | `chars` | 13 | _DELE | 是 |
| `s_sessionid` | `chars` | 20 | 0x0000039b | 是 |
| `s_srcmac` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 52:56:ff:97:96:d5；02:1a:c5:01:00:00；bc:e9:2f:a5:b2:99 | 是 |
| `s_trojan_name` | `chars` | 1 | 勒索软件-Microsoft Windows SMB 渗透攻击(MS17-010) | 是 |
| `s_uripath` | `chars` | 21 | /myresource/storage | 是 |
| `s_url` | `chars` | 4 | wework.qpic.cn/bizmail/UsjicJNC1TSf3vVlbRetjGb9xicydQZmhSgys7OVbe8ZEP9aJ0joapPw/0 | 是 |
| `time` | `time` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | 2026-09-02T17:27:00；2026-09-02T20:03:28；2026-09-02T20:11:53 | 是 |
| `vendor` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | Topsec | 是 |
| `version` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25 | V3.2294.4864.1_net；V3.2294.4211.1_ias；V3.2294.3330.1_net | 是 |

## WPL rule 字段声明

| rule | 捕获字段 |
| --- | --- |
| `topas_audit_alert_log` | `dev_ip`, `dev_name`, `dev_type`, `i_alarm_times`, `i_cip_attr_number`, `i_cip_object`, `i_cip_service`, `i_currentbps`, `i_currentpps`, `i_dip_city_id`, `i_dip_score`, `i_dnp3_link_dest`, `i_dnp3_link_sour`, `i_dstip`, `i_dstport`, `i_file_direct`, `i_fins_command_code`, `i_fins_service_id`, `i_func`, `i_iec104_asdu_causetx_req`, `i_iec104_asdu_typeid_req`, `i_ipproto`, `i_logtime`, `i_method_code`, `i_mms_service_type`, `i_modbus_func_code`, `i_npdu_mac`, `i_npdu_net`, `i_pro_operation`, `i_protocol_version`, `i_request_func`, `i_response_func`, `i_rule_id`, `i_s7comm_func`, `i_s7comm_szl_id`, `i_sip_city_id`, `i_sip_score`, `i_sound_light_alarm`, `i_srcip`, `i_srcport`, `i_warninglevel`, `index`, `recorder`, `s_account`, `s_alarm_subtype`, `s_alarm_type`, `s_apdu_service`, `s_bvlc_function`, `s_cla_address`, `s_db_name`, `s_db_retcode`, `s_db_table_optype_1`, `s_db_user`, `s_decm_command`, `s_decmasset_dstmac`, `s_decmasset_os`, `s_decmasset_protocol_name`, `s_decmasset_vendor`, `s_devid`, `s_dnp3_app_object`, `s_domain`, `s_dstmac`, `s_eid`, `s_file_context`, `s_file_filename`, `s_file_inpath`, `s_file_pcapname`, `s_filename`, `s_hostinfo_other`, `s_hostinfo_user`, `s_iec104_asdu_causetx_res`, `s_iec104_asdu_typeid_res`, `s_interface`, `s_interface_uuid`, `s_method_code`, `s_mms_objectName_domainId`, `s_mms_objectName_itemId`, `s_modbus_coil_val`, `s_modbus_reg_val`, `s_npdu_type`, `s_plc_number`, `s_pro_addr`, `s_pro_block_type`, `s_protocol`, `s_protocolgroup`, `s_remark`, `s_request_param`, `s_s7comm_address`, `s_s7comm_cla_pi_server`, `s_sessionid`, `s_srcmac`, `s_uripath`, `s_url`, `time`, `vendor`, `version` |
| `topas_audit_security_log` | `dev_ip`, `dev_name`, `dev_type`, `i_alarm_times`, `i_dip_city_id`, `i_dip_score`, `i_dstip`, `i_dstport`, `i_ipproto`, `i_linkage`, `i_logtime`, `i_rule_id`, `i_sip_city_id`, `i_sip_score`, `i_sound_light_alarm`, `i_srcip`, `i_srcport`, `i_warninglevel`, `index`, `recorder`, `s_affected_service`, `s_alarm_subtype`, `s_alarm_type`, `s_application`, `s_attack_type`, `s_cve`, `s_devid`, `s_dstmac`, `s_eid`, `s_file_pcapname`, `s_hostinfo_other`, `s_hostinfo_user`, `s_ips_os`, `s_police_attack`, `s_pop`, `s_protocol`, `s_protocolgroup`, `s_remark`, `s_srcmac`, `s_trojan_name`, `time`, `vendor`, `version` |

## 逐条解析状态

| 样本行 | 状态 | 字段数 | 错误 |
| ---: | --- | ---: | --- |
| 1 | `OK` | 43 |  |
| 2 | `OK` | 36 |  |
| 3 | `OK` | 33 |  |
| 4 | `OK` | 34 |  |
| 5 | `OK` | 33 |  |
| 6 | `OK` | 34 |  |
| 7 | `OK` | 34 |  |
| 8 | `OK` | 31 |  |
| 9 | `OK` | 32 |  |
| 10 | `OK` | 34 |  |
| 11 | `OK` | 34 |  |
| 12 | `OK` | 34 |  |
| 13 | `OK` | 35 |  |
| 14 | `OK` | 34 |  |
| 15 | `OK` | 35 |  |
| 16 | `OK` | 34 |  |
| 17 | `OK` | 34 |  |
| 18 | `OK` | 33 |  |
| 19 | `OK` | 33 |  |
| 20 | `OK` | 35 |  |
| 21 | `OK` | 34 |  |
| 22 | `OK` | 33 |  |
| 23 | `OK` | 36 |  |
| 24 | `OK` | 33 |  |
| 25 | `OK` | 34 |  |
