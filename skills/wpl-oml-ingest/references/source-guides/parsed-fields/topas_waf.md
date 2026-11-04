# WPL 解析字段汇总：`topas_waf`

> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。

- WPL：`models/wpl/topas_waf/parse.wpl`
- 样本：`data/in_dat/topas_waf/gen.dat`
- 样本 SHA-256：`f8b328d2cc808956623257232a514525cb07bdc46c51a70906cac15a0b8d84ea`（用于保证重复生成结果可复核）
- 输入：8 条；逐条解析成功：8；失败：0；未运行：0

## 字段汇总

| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |
| --- | --- | ---: | --- | --- |
| `action` | `chars` | 1, 2, 4, 7 | deny；detect；alert | 是 |
| `action_data` | `chars` | 1, 2, 7 | - | 是 |
| `attack_bytes` | `digit` | 4 | 0 | 是 |
| `attack_msgs` | `chars` | 4 |  | 是 |
| `attack_packets` | `digit` | 4 | 0 | 是 |
| `attack_status` | `chars` | 4 | continue | 是 |
| `attack_type` | `chars` | 4 | http concur connection flood | 是 |
| `client_ip` | `chars` | 1, 2, 5, 7 | 11.0.27.5 | 是 |
| `cur_cfg_value` | `chars` | 4 | 2 | 是 |
| `cur_time` | `chars` | 4 | 2026-09-02 11:00:00 | 是 |
| `defense_method` | `chars` | 4 |  | 是 |
| `dev` | `chars` | 1, 2, 3, 4, 5, 7, 8 | TopsecOS | 是 |
| `dev_id` | `chars` | 6 | Q2106085363 | 是 |
| `dev_ip` | `chars` | 6 | 11.0.27.5 | 是 |
| `dev_name` | `chars` | 6 | TopsecOS | 是 |
| `dev_type` | `chars` | 6 | 0 | 是 |
| `dmac` | `chars` | 6, 8 | ff:ff:ff:ff:ff:ff | 是 |
| `domain` | `chars` | 3 | test | 是 |
| `downstream` | `digit` | 5 | 5382 | 是 |
| `dport` | `chars` | 1, 2, 5, 6, 7, 8 | 80；443；1500 | 是 |
| `dst` | `chars` | 6, 8 | 192.168.198.255；255.255.255.255 | 是 |
| `event` | `chars` | 3 | 1 | 是 |
| `event_id` | `chars` | 7 | 3621224 | 否 |
| `event_type` | `chars` | 1, 7 | ATTACK_SQLI；ATTACK_LEAKAGE | 是 |
| `filename` | `chars` | 2, 3 | /SE/waf/upload_cache/aaron.zip；/config | 是 |
| `hiredate` | `time` | 1, 2, 3, 4 | 2026-09-02T11:00:00 | 是 |
| `host` | `chars` | 1, 2, 5, 7 | 192.168.104.92；；mhssbc.shmh.gov.cn | 是 |
| `http_args` | `chars` | 1, 2, 5, 7 | - | 是 |
| `http_detail` | `chars` | 1, 7 | Matched Data:  http://192.168.104.92/ecshop/?and 1=(select count(*) from master.dbo.sysobjects where xtype = 'x' and name = '...；Matched Data: found within RESPONSE_HEADERS:Server: Apache-Coyote/1.1 | 是 |
| `http_method` | `chars` | 1, 2, 5, 7 | GET；POST | 是 |
| `http_referer` | `chars` | 1, 2, 5, 7 | http://192.168.104.92/ecshop/?and%201=(select%20count(*)%20from%20master.dbo.sysobjects%20where%20xtype%20=%20%27x%27%20and%2...；http://172.15.85.1/upload.html；- | 是 |
| `http_status` | `chars` | 1, 2, 5, 7 | 403；200；404 | 是 |
| `http_useragent` | `chars` | 1, 2, 5, 7 | Mozilla/5.0 (Windows NT 6.1; WOW64; rv:48.0) Gecko/20100101 Firefox/48.0；Mozilla/5.0 (X11; Ubuntu; Linux i686; rv:11.0) Gecko/20100101 Firefox/11.0；curl/7.29.0 | 是 |
| `id` | `chars` | 1, 2, 3, 4, 5, 7, 8 | ngtos | 是 |
| `index` | `chars` | 6, 8 | 204；2460 | 是 |
| `ip` | `chars` | 3 | 11.0.27.5 | 是 |
| `msg` | `chars` | 1, 7 | SQL SELECT Statement Anomaly Detection Alert；\"HTTP Response Header Information Leakage\" | 是 |
| `op` | `chars` | 6, 8 | deny | 是 |
| `policy_name` | `chars` | 4 | 12 | 是 |
| `pri` | `chars` | 1, 2, 3, 4, 5, 7, 8 | warning；emergent | 是 |
| `proto` | `chars` | 6, 8 | 17 | 是 |
| `protocol` | `chars` | 1, 2, 5, 7 | http；https | 是 |
| `real_ip` | `chars` | 1, 2, 5, 7 | 11.0.27.5 | 是 |
| `recorder` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8 | waf_attack；virus；waf_tamper | 是 |
| `reqhdr` | `chars` | 1, 7 | - | 是 |
| `rsphdr` | `chars` | 1, 7 | - | 是 |
| `rule_id` | `chars` | 1, 7 | 1040020；1060002 | 是 |
| `sdev` | `chars` | 6, 8 | feth0 | 是 |
| `server` | `chars` | 1, 2, 5, 7 | test；pro1；志愿献血者俱乐部 | 是 |
| `server_ip` | `chars` | 1, 2, 5, 7 | 11.0.27.5 | 是 |
| `service` | `chars` | 4 |  | 是 |
| `severity` | `chars` | 1, 7 | High；Medium | 是 |
| `smac` | `chars` | 6, 8 | fc:73:fb:c8:bf:ff；fc:2f:ef:46:e3:25 | 是 |
| `sport` | `chars` | 1, 2, 5, 6, 7, 8 | 64544；36285；51954 | 是 |
| `src` | `chars` | 6, 8 | 192.168.198.204；0.0.0.0 | 是 |
| `src_addr_list` | `chars` | 4 |  | 是 |
| `time` | `time` | 5, 6, 7, 8 | 2026-09-02T16:00:17；2026-09-02T18:45:28；2026-09-02T19:16:43 | 是 |
| `total_bytes` | `digit` | 4 | 0 | 是 |
| `total_packets` | `digit` | 4 | 22 | 是 |
| `type` | `chars` | 1, 2, 3, 4, 5, 7, 8 | waf；pf | 是 |
| `unit` | `chars` | 4 | conns | 是 |
| `upstream` | `digit` | 5 | 181 | 是 |
| `url` | `chars` | 1, 2, 5, 7 | /ecshop/data/brandlogo/1240803412367015368.gif；/upload_file.php；/login.action | 是 |
| `vendor` | `chars` | 6 | topsec | 是 |
| `version` | `chars` | 1, 2, 3, 4, 5, 7, 8 | 2.1 | 是 |
| `vsid` | `chars` | 1, 2, 3, 4, 5, 7, 8 | 0 | 是 |
| `zone_name` | `chars` | 4 | test | 是 |

## WPL rule 字段声明

| rule | 捕获字段 |
| --- | --- |
| `ignore` | （无命名捕获） |
| `topas_waf_ads_attack` | `action`, `attack_bytes`, `attack_msgs`, `attack_packets`, `attack_status`, `attack_type`, `cur_cfg_value`, `cur_time`, `defense_method`, `dev`, `hiredate`, `id`, `policy_name`, `pri`, `recorder`, `service`, `src_addr_list`, `total_bytes`, `total_packets`, `type`, `unit`, `version`, `vsid`, `zone_name` |
| `topas_waf_attack` | `action`, `action_data`, `client_ip`, `dev`, `dport`, `event_type`, `hiredate`, `host`, `http_args`, `http_detail`, `http_method`, `http_referer`, `http_status`, `http_useragent`, `id`, `msg`, `pri`, `protocol`, `real_ip`, `recorder`, `reqhdr`, `rsphdr`, `rule_id`, `server`, `server_ip`, `severity`, `sport`, `type`, `url`, `version`, `vsid` |
| `topas_waf_attack_v2` | `action`, `action_data`, `client_ip`, `dev`, `dport`, `event_type`, `host`, `http_args`, `http_detail`, `http_method`, `http_referer`, `http_status`, `http_useragent`, `id`, `msg`, `pri`, `protocol`, `real_ip`, `recorder`, `reqhdr`, `rsphdr`, `rule_id`, `server`, `server_ip`, `severity`, `sport`, `time`, `type`, `url`, `version`, `vsid` |
| `topas_waf_pf` | `dev_id`, `dev_ip`, `dev_name`, `dev_type`, `dmac`, `dport`, `dst`, `index`, `op`, `proto`, `recorder`, `sdev`, `smac`, `sport`, `src`, `time`, `vendor` |
| `topas_waf_pf_v2` | `dev`, `dmac`, `dport`, `dst`, `id`, `index`, `op`, `pri`, `proto`, `recorder`, `sdev`, `smac`, `sport`, `src`, `time`, `type`, `version`, `vsid` |
| `topas_waf_tamper` | `dev`, `domain`, `event`, `filename`, `hiredate`, `id`, `ip`, `pri`, `recorder`, `server_ip`, `type`, `version`, `vsid` |
| `topas_waf_traffic` | `client_ip`, `dev`, `downstream`, `dport`, `host`, `http_args`, `http_method`, `http_referer`, `http_status`, `http_useragent`, `id`, `pri`, `protocol`, `real_ip`, `recorder`, `server`, `server_ip`, `sport`, `time`, `type`, `upstream`, `url`, `version`, `vsid` |
| `topas_waf_virus` | `action`, `action_data`, `client_ip`, `dev`, `dport`, `filename`, `hiredate`, `host`, `http_args`, `http_method`, `http_referer`, `http_status`, `http_useragent`, `id`, `pri`, `protocol`, `real_ip`, `recorder`, `server`, `server_ip`, `sport`, `type`, `url`, `version`, `vsid` |

## 逐条解析状态

| 样本行 | 状态 | 字段数 | 错误 |
| ---: | --- | ---: | --- |
| 1 | `OK` | 31 |  |
| 2 | `OK` | 25 |  |
| 3 | `OK` | 12 |  |
| 4 | `OK` | 24 |  |
| 5 | `OK` | 24 |  |
| 6 | `OK` | 17 |  |
| 7 | `OK` | 32 |  |
| 8 | `OK` | 18 |  |
