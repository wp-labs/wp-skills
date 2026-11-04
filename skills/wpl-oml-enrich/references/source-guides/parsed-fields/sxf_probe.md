# WPL 解析字段汇总：`sxf_probe`

> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。

- WPL：`models/wpl/sxf_probe/parse.wpl`
- 样本：`data/in_dat/sxf_probe/gen.dat`
- 样本 SHA-256：`f376c31da1db2426d1ec993f79f36ded8e228425c385bd6d378c27bb395c16f0`（用于保证重复生成结果可复核）
- 输入：8 条；逐条解析成功：8；失败：0；未运行：0

## 字段汇总

| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |
| --- | --- | ---: | --- | --- |
| `Additional` | `{'array': 'auto'}` | 5 | [] | 是 |
| `Answers` | `{'array': 'obj'}` | 5 | [{"meta":"obj","name":"obj","value":{"Obj":{"Class":{"meta":"digit","name":"Class","value":{"Digit":1}},"RDLength":{"meta":"digit","name":"RDLength","value":{"Digit":4}},"RData":{… | 是 |
| `Authority` | `{'array': 'auto'}` | 5 | [] | 是 |
| `DSReq` | `chars` | 2 | 20250522 | 是 |
| `DSRsp` | `chars` | 2 | 20250522 | 是 |
| `HHReq` | `chars` | 2 | 10 | 是 |
| `HHRsp` | `chars` | 2 | 10 | 是 |
| `Questions` | `{'array': 'obj'}` | 4, 5 | [{"meta":"obj","name":"obj","value":{"Obj":{"QClass":{"meta":"digit","name":"QClass","value":{"Digit":1}},"QName":{"meta":"chars","name":"QName","value":{"Chars":"2.9.9.9.in-addr.… | 是 |
| `aa` | `digit` | 4, 5 | 0 | 是 |
| `aclasses` | `chars` | 5 | 1 | 是 |
| `ad` | `digit` | 4, 5 | 0 | 是 |
| `afver` | `chars` | 2, 4, 5 | TS3.0.91.12428 Build20241231 | 是 |
| `ancnt` | `digit` | 4, 5 | 0；1 | 是 |
| `answers` | `chars` | 5 | 192.168.1.1 | 是 |
| `appproto` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8 | SMB；HTTP；DNS | 是 |
| `arcnt` | `digit` | 4, 5 | 0 | 是 |
| `argument` | `chars` | 1 | {\"file_id\":171800789269} | 是 |
| `attack_count` | `digit` | 3 | 1 | 是 |
| `atypes` | `chars` | 5 | 1 | 是 |
| `bcc` | `chars` | 8 |  | 是 |
| `cc` | `chars` | 6, 7, 8 | ；\"=?gb2312?B?yczRx7ar?=\" <358472841@qq.com> | 是 |
| `cd` | `digit` | 4, 5 | 0 | 是 |
| `cf` | `digit` | 4, 5 | 128；385 | 是 |
| `command` | `digit` | 1 | 6 | 是 |
| `cookie` | `chars` | 2 | JSESSIONID=g545C2Tm9w183JfWFN52xgLaR7jLmiY85q8sU3mxGsUqCoaKXBkR!701969372 | 是 |
| `date` | `chars` | 6, 7, 8 | Wed, 2 Sep 2026 19:46:22 +0800；Wed, 2 Sep 2026 09:22:34 +0800；Wed, 2 Sep 2026 10:57:51 +0800 | 是 |
| `devname` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8 | SANGFOR STA | 是 |
| `ds` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8 | 20250522；20250521 | 是 |
| `dst_ip` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8 | 11.0.27.5 | 是 |
| `dst_ip_req` | `chars` | 2 | 60.2.8.133 | 是 |
| `dst_ip_rsp` | `chars` | 2 | 172.16.211.111 | 是 |
| `dst_port` | `digit` | 1, 2, 3, 4, 5, 6, 7, 8 | 445；80；53 | 是 |
| `dst_port_req` | `digit` | 2 | 80 | 是 |
| `dst_port_rsp` | `digit` | 2 | 65127 | 是 |
| `duration` | `digit` | 2 | 31 | 是 |
| `dzone` | `digit` | 2, 4, 5 | 2 | 是 |
| `expires` | `chars` | 2 |  | 是 |
| `file_info` | `chars` | 6, 7, 8 | [{\"charset\":\"us-ascii\",\"depth\":2,\"extract_bytes\":23,\"file_type\":\"body\",\"fuid\":\"L88K1PGfQeJ96UuJ3QbMMNa\",\"is_orig\":false,\"mime_type\":\"text/plain\",\"seen_bytes…；[{\"charset\":\"GB2312\",\"depth\":3,\"extract_bytes\":55,\"file_type\":\"body\",\"fuid\":\"Lgqkn2TcND51W7GkfprD5jj\",\"is_orig\":false,\"mime_type\":\"text/plain\",\"seen_bytes\"…；[{\"charset\":\"gb2312\",\"depth\":3,\"extract_bytes\":508,\"file_type\":\"body\",\"fuid\":\"LHL6A9V3ipb9UGfVhGGRS3j\",\"is_orig\":true,\"mime_type\":\"text/html\",\"seen_bytes\":… | 是 |
| `flags` | `digit` | 1 | 0 | 是 |
| `flags2` | `digit` | 1 | 0 | 是 |
| `from` | `chars` | 6, 7, 8 | \"xjj1@sip.com\" <xjj1@sip.com>；\"sipt1@sipt.com\" <sipt1@sipt.com>；\"renxl_sangfor\" <renxl_sangfor@126.com> | 是 |
| `fuids` | `chars` | 6, 7, 8 | L88K1PGfQeJ96UuJ3QbMMNa\|L20zB61iepX5Vk1RyXf6F25；Lgqkn2TcND51W7GkfprD5jj\|L9w33h9JbBVltfs1QLcK8Ai\|LMRQEk1SNrI503TkABl2wI2；LHL6A9V3ipb9UGfVhGGRS3j | 是 |
| `helo` | `chars` | 8 | sangfor-6f08855 | 是 |
| `helo_reply` | `chars` | 8 | mail\|PIPELINING\|AUTH LOGIN PLAIN \|AUTH=LOGIN PLAIN\|coremail 1Uxr2xKj7kG0xkI17xGrU7I0s8FY2U3Uj8Cz28x1UUUUU7Ic2I0Y2UF7MxP0UCa0xDrUUUUj\|STARTTLS\|8BITMIME | 是 |
| `hh` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8 | 10；16；20 | 是 |
| `host` | `chars` | 2 | jh.tszscq.org | 是 |
| `id` | `digit` | 4, 5 | 1 | 是 |
| `in_reply_to` | `chars` | 6, 7, 8 |  | 是 |
| `iptype` | `chars, digit` | 1, 2, 3, 4, 5, 6, 7, 8 | 4 | 是 |
| `is_orig` | `bool` | 1 | True | 是 |
| `l3proto` | `digit` | 3 | 0 | 是 |
| `l7proto` | `digit` | 3 | 51 | 是 |
| `last_command` | `chars` | 8 | . | 是 |
| `last_reply_code` | `digit` | 8 | 250 | 是 |
| `last_reply_msg` | `chars` | 8 | Mail OK queued as smtp1,C8mowAAHbvqVec1a7XMaDA--.50836S2 1523415455 | 是 |
| `length` | `digit` | 4, 5 | 38；54 | 是 |
| `logid` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8 | 47881916615892；47879314647529；47814774406879 | 是 |
| `logtype` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8 | smb；http_session；netflow | 是 |
| `mailfrom` | `chars` | 8 | FROM: <renxl_sangfor@126.com> | 是 |
| `message_id` | `digit` | 1 | 1142 | 是 |
| `method` | `chars` | 2 | POST | 是 |
| `mime_version` | `chars` | 6, 7, 8 | 1.0 | 是 |
| `msg_id` | `chars` | 6, 7, 8 | <201809181946228522042@sip.com>；<2018080709223400759812@sipt.com>；<201804111057411092148@126.com> | 是 |
| `nAppCrc` | `digit` | 3 | 643473918 | 是 |
| `nNetAction` | `digit` | 3 | 1 | 是 |
| `nPolicyId` | `digit` | 3 | 2416496260 | 是 |
| `nPrivateType` | `digit` | 3 | 51 | 是 |
| `nProtocol` | `chars` | 3 | TCP | 是 |
| `nServCrc` | `digit` | 3 | 3281598801 | 是 |
| `nType` | `digit` | 3 | 1 | 是 |
| `nscnt` | `digit` | 4, 5 | 0 | 是 |
| `opcode` | `digit` | 4, 5 | 0 | 是 |
| `process_id` | `digit` | 1 | 65279 | 是 |
| `qclasses` | `chars` | 4, 5 | 1 | 是 |
| `qdcnt` | `digit` | 4, 5 | 1 | 是 |
| `qr` | `digit` | 4, 5 | 0；1 | 是 |
| `qtypes` | `chars` | 4, 5 | 12 | 是 |
| `queries` | `chars` | 4, 5 | 2.9.9.9.in-addr.arpa | 是 |
| `ra` | `digit` | 4, 5 | 0；1 | 是 |
| `rcode` | `digit` | 4, 5 | 0 | 是 |
| `rcptto` | `chars` | 8 | TO: <573069742@qq.com>\|TO: <358472841@qq.com> | 是 |
| `rd` | `digit` | 4, 5 | 1 | 是 |
| `receiveds` | `chars` | 6, 7, 8 | from pc-PC ([200.200.221.73])\t(envelope-sender <xjj1@sip.com>)\tby 200.200.221.86 with ESMTP\tfor <xjj_ser@sip.com>; Tue, 18 Sep 2018 19:46:26 +0800；from pc-PC ([200.200.221.82])\t(envelope-sender <sipt1@sipt.com>)\tby 200.200.221.76 with ESMTP\tfor <sipt2@sipt.com>; Tue, 07 Aug 2018 09:22:57 +0800； | 是 |
| `referer` | `chars` | 2 | http://jh.tszscq.org/tskjjh/login/login!qtlogin.do | 是 |
| `reply_to` | `chars` | 6, 7, 8 |  | 是 |
| `req_body` | `chars` | 2 | username=baijie661102&password=661102&yzm=7966 | 是 |
| `req_body_len` | `digit` | 2 | 46 | 是 |
| `req_content_type` | `chars` | 2 | application/x-www-form-urlencoded | 是 |
| `req_head` | `chars` | 2 | POST /tskjjh/login/login!check.do?t=0.2378349116086358 HTTP/1.1\r\nHost: jh.tszscq.org\r\nConnection: keep-alive\r\nContent-Length: 46\r\nAccept: */*\r\nOrigin: http://jh.tszscq.o… | 是 |
| `req_len` | `digit` | 2 | 628 | 是 |
| `req_ts` | `digit` | 2 | 1747879314120 | 是 |
| `request_flow` | `digit` | 3 | 571 | 是 |
| `request_pack` | `digit` | 3 | 6 | 是 |
| `response_flow` | `digit` | 3 | 421 | 是 |
| `response_pack` | `digit` | 3 | 5 | 是 |
| `rsp_body` | `chars` | 2 | 5 | 是 |
| `rsp_body_len` | `digit` | 2 | 1 | 是 |
| `rsp_content_type` | `chars` | 2 |  | 是 |
| `rsp_head` | `chars` | 2 | HTTP/1.1 200 OK\r\nDate: Thu, 22 Nov 2018 01:38:16 GMT\r\nContent-Length: 1\r\nContent-Language: zh-CN\r\n\r\n | 是 |
| `rsp_len` | `digit` | 2 | 101 | 是 |
| `rsp_ts` | `digit` | 2 | 1747879314123 | 是 |
| `server` | `chars` | 2 |  | 是 |
| `session_start` | `digit` | 3 | 1747814770 | 是 |
| `session_state` | `digit` | 3 | 4 | 是 |
| `session_time` | `digit` | 3 | 0 | 是 |
| `src_ip` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8 | 11.0.27.5 | 是 |
| `src_ip_req` | `chars` | 2 | 172.16.211.111 | 是 |
| `src_ip_rsp` | `chars` | 2 | 60.2.8.133 | 是 |
| `src_port` | `digit` | 1, 2, 3, 4, 5, 6, 7, 8 | 50877；65127；53729 | 是 |
| `src_port_req` | `digit` | 2 | 65127 | 是 |
| `src_port_rsp` | `digit` | 2 | 80 | 是 |
| `status` | `digit` | 1 | 0 | 是 |
| `status_code` | `digit` | 2 | 200 | 是 |
| `sub_command` | `digit` | 1 | 0 | 是 |
| `subject` | `chars` | 6, 7, 8 | mail_3；=?GB2312?B?zsS8/snzvMajrM7EvP7T0Lrz17rD+6OsINPQxNrI3Q==?=；=?gb2312?B?1f2zo9PKvP6yu7T4uL28/g==?= | 是 |
| `szone` | `digit` | 2, 4, 5 | 2 | 是 |
| `tc` | `digit` | 4, 5 | 0 | 是 |
| `to` | `chars` | 6, 7, 8 | xjj_ser <xjj_ser@sip.com>；sipt2 <sipt2@sipt.com>；\"573069742\" <573069742@qq.com> | 是 |
| `trans_depth` | `digit` | 6, 7, 8 | 1 | 是 |
| `transproto` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8 | TCP；UDP | 是 |
| `tree` | `chars` | 1 | \u0000 | 是 |
| `tree_id` | `digit` | 1 | 49 | 是 |
| `tree_service` | `chars` | 1 | \u0000 | 是 |
| `ts` | `time` | 1, 2, 3, 4, 5, 6, 7, 8 | 2026-09-02T02:45:16；2026-09-02T02:01:54；2026-09-02T08:06:14 | 是 |
| `ttls` | `chars` | 5 | 60 | 是 |
| `uid` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8 | 2729001902；3789395679；540438718 | 是 |
| `uri` | `chars` | 2 | /tskjjh/login/login!check.do?t=0.2378349116086358 | 是 |
| `user` | `chars` | 6, 7, 8 | xjj_ser@sip.com；sipt2@sipt.com；renxl_sangfor | 是 |
| `user_agent` | `chars` | 2, 6, 7, 8 | Mozilla/5.0 (Windows NT 6.1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/60.0.3112.90 Safari/537.36；Foxmail 7, 2, 6, 40[cn]；Foxmail 6, 15, 201, 23 [en] | 是 |
| `user_id` | `digit` | 1 | 87960930222193 | 是 |
| `username` | `chars` | 1 | anonymous | 是 |
| `vendor` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8 | sangfor | 是 |
| `version` | `digit` | 1 | 2 | 是 |
| `word_count` | `digit` | 1 | 0 | 是 |
| `x_forwarded_for` | `chars` | 2 |  | 是 |
| `x_originating_ip` | `chars` | 6, 7, 8 |  | 是 |
| `z` | `digit` | 4, 5 | 0 | 是 |

## WPL rule 字段声明

| rule | 捕获字段 |
| --- | --- |
| `sxf_probe_dns_request` | `Additional`, `Answers`, `Authority`, `Questions`, `aa`, `aclasses`, `ad`, `afver`, `ancnt`, `answers`, `appproto`, `arcnt`, `atypes`, `cd`, `cf`, `devname`, `ds`, `dst_ip`, `dst_port`, `dzone`, `hh`, `id`, `iptype`, `length`, `logid`, `logtype`, `nscnt`, `opcode`, `qclasses`, `qdcnt`, `qr`, `qtypes`, `queries`, `ra`, `rcode`, `rd`, `src_ip`, `src_port`, `szone`, `tc`, `transproto`, `ts`, `ttls`, `uid`, `vendor`, `z` |
| `sxf_probe_dns_response` | `Additional`, `Answers`, `Authority`, `Questions`, `aa`, `aclasses`, `ad`, `afver`, `ancnt`, `answers`, `appproto`, `arcnt`, `atypes`, `cd`, `cf`, `devname`, `ds`, `dst_ip`, `dst_port`, `dzone`, `hh`, `id`, `iptype`, `length`, `logid`, `logtype`, `nscnt`, `opcode`, `qclasses`, `qdcnt`, `qr`, `qtypes`, `queries`, `ra`, `rcode`, `rd`, `src_ip`, `src_port`, `szone`, `tc`, `transproto`, `ts`, `ttls`, `uid`, `vendor`, `z` |
| `sxf_probe_http_session` | `DSReq`, `DSRsp`, `HHReq`, `HHRsp`, `afver`, `appproto`, `cookie`, `devname`, `ds`, `dst_ip`, `dst_ip_req`, `dst_ip_rsp`, `dst_port`, `dst_port_req`, `dst_port_rsp`, `duration`, `dzone`, `expires`, `hh`, `host`, `iptype`, `logid`, `logtype`, `method`, `referer`, `req_body`, `req_body_len`, `req_content_type`, `req_head`, `req_len`, `req_ts`, `rsp_body`, `rsp_body_len`, `rsp_content_type`, `rsp_head`, `rsp_len`, `rsp_ts`, `server`, `set_cookie`, `src_ip`, `src_ip_req`, `src_ip_rsp`, `src_port`, `src_port_req`, `src_port_rsp`, `status_code`, `szone`, `transproto`, `ts`, `uid`, `uri`, `user_agent`, `vendor`, `x_forwarded_for` |
| `sxf_probe_imap` | `appproto`, `bcc`, `cc`, `date`, `devname`, `ds`, `dst_ip`, `dst_port`, `file_info`, `from`, `fuids`, `helo`, `helo_reply`, `hh`, `in_reply_to`, `iptype`, `last_command`, `last_reply_code`, `last_reply_msg`, `logid`, `logtype`, `mailfrom`, `mime_version`, `msg_id`, `rcptto`, `receiveds`, `reply_to`, `src_ip`, `src_port`, `subject`, `to`, `trans_depth`, `transproto`, `ts`, `uid`, `user`, `user_agent`, `vendor`, `x_originating_ip` |
| `sxf_probe_netflow` | `appproto`, `attack_count`, `devname`, `ds`, `dst_ip`, `dst_port`, `hh`, `iptype`, `l3proto`, `l7proto`, `logid`, `logtype`, `nAppCrc`, `nNetAction`, `nPolicyId`, `nPrivateType`, `nProtocol`, `nServCrc`, `nType`, `request_flow`, `request_pack`, `response_flow`, `response_pack`, `session_start`, `session_state`, `session_time`, `src_ip`, `src_port`, `transproto`, `ts`, `uid`, `vendor` |
| `sxf_probe_pop3` | `appproto`, `bcc`, `cc`, `date`, `devname`, `ds`, `dst_ip`, `dst_port`, `file_info`, `from`, `fuids`, `helo`, `helo_reply`, `hh`, `in_reply_to`, `iptype`, `last_command`, `last_reply_code`, `last_reply_msg`, `logid`, `logtype`, `mailfrom`, `mime_version`, `msg_id`, `rcptto`, `receiveds`, `reply_to`, `src_ip`, `src_port`, `subject`, `to`, `trans_depth`, `transproto`, `ts`, `uid`, `user`, `user_agent`, `vendor`, `x_originating_ip` |
| `sxf_probe_smb` | `appproto`, `argument`, `command`, `devname`, `ds`, `dst_ip`, `dst_port`, `flags`, `flags2`, `hh`, `iptype`, `is_orig`, `logid`, `logtype`, `message_id`, `process_id`, `src_ip`, `src_port`, `status`, `sub_command`, `transproto`, `tree`, `tree_id`, `tree_service`, `ts`, `uid`, `user_id`, `username`, `vendor`, `version`, `word_count` |
| `sxf_probe_smtp` | `appproto`, `bcc`, `cc`, `date`, `devname`, `ds`, `dst_ip`, `dst_port`, `file_info`, `from`, `fuids`, `helo`, `helo_reply`, `hh`, `in_reply_to`, `iptype`, `last_command`, `last_reply_code`, `last_reply_msg`, `logid`, `logtype`, `mailfrom`, `mime_version`, `msg_id`, `rcptto`, `receiveds`, `reply_to`, `src_ip`, `src_port`, `subject`, `to`, `trans_depth`, `transproto`, `ts`, `uid`, `user`, `user_agent`, `vendor`, `x_originating_ip` |

## 逐条解析状态

| 样本行 | 状态 | 字段数 | 错误 |
| ---: | --- | ---: | --- |
| 1 | `OK` | 31 |  |
| 2 | `OK` | 53 |  |
| 3 | `OK` | 32 |  |
| 4 | `OK` | 39 |  |
| 5 | `OK` | 46 |  |
| 6 | `OK` | 31 |  |
| 7 | `OK` | 31 |  |
| 8 | `OK` | 39 |  |
