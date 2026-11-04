# WPL 解析字段汇总：`topas_ips`

> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。

- WPL：`models/wpl/topas_ips/parse.wpl`
- 样本：`data/in_dat/topas_ips/gen.dat`
- 样本 SHA-256：`3f9e29189b41e3d2fe6e0d3ae6b8a56d47109ff267df79bdfaab679645bf262e`（用于保证重复生成结果可复核）
- 输入：9 条；逐条解析成功：9；失败：0；未运行：0

## 字段汇总

| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |
| --- | --- | ---: | --- | --- |
| `app` | `chars` | 1, 2 | HTTP；FTP | 是 |
| `app_pro` | `chars` | 1, 2 | 1；FTP | 是 |
| `appendix` | `chars` | 1, 2 | (URL=http://www.example.com/admbook/write.php)； | 是 |
| `application` | `chars` | 3 | FTP | 是 |
| `client` | `chars` | 1 | unknown,sun-tzu | 是 |
| `cmd` | `chars` | 4 | RETR | 是 |
| `command` | `chars` | 9 | select current schema from sysibm.sysdummy1 | 是 |
| `cve` | `chars` | 1 |  | 是 |
| `dbname` | `chars` | 9 | SAMPLE | 是 |
| `dbtype` | `chars` | 9 | db2 | 是 |
| `ddev` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | ；feth1 | 是 |
| `deal_size` | `digit` | 5, 6 | 68836；3691 | 是 |
| `dev_ip` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | 11.0.27.5 | 是 |
| `dev_name` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | TopsecOS； | 是 |
| `dev_type` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | 1；4 | 是 |
| `dgeo` | `chars` | 1, 2 | Private IP；美国 | 是 |
| `dip` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | 11.0.27.5 | 是 |
| `dipv6` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 |  | 是 |
| `direction` | `chars` | 1, 2, 3 | c2s；s2c | 是 |
| `dmac` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | 00:00:00:00:00:02；00:90:0B:3E:C0:DA；00:0C:29:DC:86:60 | 是 |
| `dport` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | 80；49946；54656 | 是 |
| `file` | `chars` | 1, 2, 3, 4 | ；code哼red2.exe；04--csrss.exe | 是 |
| `file_name` | `chars` | 5, 6 | SecureCRTPortable.exe；CVE__2013-4123__CVE 2013-4123 __1.1.181.233.pcap | 是 |
| `file_size` | `digit` | 5, 6 | 68836；3691 | 是 |
| `filesize` | `digit` | 2, 3 | 8192；104470784514048 | 是 |
| `filetype` | `chars` | 2, 3 | EXE | 是 |
| `fingerprint` | `chars` | 1 | 2,474554# | 是 |
| `host_name` | `chars` | 6 | 10232-SSG | 是 |
| `index` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | 301；302；404 | 是 |
| `level` | `chars` | 1, 2 | 1；4 | 是 |
| `md5` | `chars` | 2, 3 | 13296f528d570e126b7671639f21574；342271f6142e7c70805b8a81e1ba5f5c | 是 |
| `method` | `chars` | 1, 2 | POST；STOR | 是 |
| `msg` | `chars` | 1, 2 | 22222；13296f528d570e126b7671639f215745 | 是 |
| `nfs_op` | `chars` | 5 | read | 是 |
| `nfs_proc` | `chars` | 5 | compound | 是 |
| `nfs_version` | `chars` | 5 | 0 | 是 |
| `op` | `chars` | 1, 2 | 1；alert | 是 |
| `operation` | `chars` | 5, 6 | 1；0 | 是 |
| `password` | `chars` | 7, 8, 9 | wky_send123456789wky_send123456；123456；iTZ9n9IW/b08tdYxrtHwXw== | 是 |
| `proto` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | 2；TCP | 是 |
| `recorder` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | attack；virus；audit_file | 是 |
| `repeat` | `digit` | 1, 2 | 1 | 是 |
| `req_body` | `chars` | 1 | cGFnZT0xJm5hbWU9d2hvYW1pJnVybD0mZW1haWw9d2hvYW1pQFNVTlRaVS5DT00maWNxPSZtZXNzYWdlPUklMjBsb3ZlJTIwaXRhbGlhbiUyMGd1eXNl | 是 |
| `req_header` | `chars` | 1 | UE9TVCAvYWRtYm9vay93cml0ZS5waHAgSFRUUC8xLjENClJlZmVyZXI6IGh0dHA6Ly93d3cuc3RvbmVkY29kZXIub3JnL2FkbWJvb2svaW5kZXgucGhwDQpYLUZvcndhcmRlZC1Gb3I6IEdVRVNTX1dIQVQ6JztpZiAoaXNzZXQoJF9HRVR… | 是 |
| `resp_body` | `chars` | 1 | UHduVCE= | 是 |
| `resp_header` | `chars` | 1 | SFRUUC8xLjEgMjAwIE9LDQpTZXJ2ZXI6IEFwYWNoZQ0KTGFzdC1Nb2RpZmllZDogTW9uLCAwMiBGZWIgMjAwNCAxMTozMjo0MSBHTVQNCkVUYWc6ICJhODQo= | 是 |
| `response_code` | `chars` | 1 | 200 OK | 是 |
| `result` | `chars` | 1, 5, 6 | 0 | 是 |
| `ret` | `chars` | 4 | Transfer complete | 是 |
| `ret_code` | `chars` | 4 | 226 | 是 |
| `retcode` | `chars` | 9 | NP01F | 是 |
| `retmsg` | `chars` | 9 |  | 是 |
| `rule` | `chars` | 1, 2 | 95000；0 | 是 |
| `sdev` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | feth1；feth0 | 是 |
| `server` | `chars` | 1 | unknown | 是 |
| `session_id` | `chars` | 6 | 4398046511149 | 是 |
| `sgeo` | `chars` | 1, 2 | Private IP；美国 | 是 |
| `sha1` | `chars` | 2 |  | 是 |
| `sid` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | 427299216830932575；5d89e577000015f；5d81a5380026851 | 是 |
| `sip` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | 11.0.27.5 | 是 |
| `sipv6` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 |  | 是 |
| `smac` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | 00:00:00:00:00:01；00:0C:29:4D:04:B8；00:0C:29:05:1C:67 | 是 |
| `smb_cmd` | `chars` | 6 | write | 是 |
| `smb_version` | `digit` | 6 | 2 | 是 |
| `sport` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | 53490；20；54454 | 是 |
| `sub_type` | `chars` | 1, 2 | ；11.1 | 是 |
| `time` | `time` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | 2026-09-02T11:00:00 | 是 |
| `tree_id` | `digit` | 6 | 9 | 是 |
| `type` | `chars` | 1, 2 | 17；11 | 是 |
| `user` | `chars` | 4 | anonymous | 是 |
| `user_name` | `chars` | 6 | topsec | 是 |
| `username` | `chars` | 7, 8, 9 | user1；liuludan；db2admin | 是 |
| `vendor` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | topsec | 是 |
| `version` | `chars` | 7, 9 | 3；SQL11011 | 是 |
| `vid` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9 |  | 是 |
| `x_forwarded_for` | `chars` | 1 | GUESS_WHAT:';if(isset(_GET[CMD])){ECHO'Hi .Master!';INI_SET('max_execution_time',0);PASSTHRU(_GET[CMD]);DIE;}echo' | 是 |
| `x_real_ip` | `chars` | 1 | 1::111 | 是 |

## WPL rule 字段声明

| rule | 捕获字段 |
| --- | --- |
| `ignore` | （无命名捕获） |
| `topas_ips_attack` | `app`, `app_pro`, `appendix`, `client`, `cve`, `ddev`, `dev_ip`, `dev_name`, `dev_type`, `dgeo`, `dip`, `dipv6`, `direction`, `dmac`, `dport`, `file`, `fingerprint`, `index`, `level`, `method`, `msg`, `op`, `proto`, `recorder`, `repeat`, `req_body`, `req_header`, `resp_body`, `resp_header`, `response_code`, `result`, `rule`, `sdev`, `server`, `sgeo`, `sid`, `sip`, `sipv6`, `smac`, `sport`, `sub_type`, `time`, `type`, `vendor`, `vid`, `x_forwarded_for`, `x_real_ip` |
| `topas_ips_audit_db` | `command`, `dbname`, `dbtype`, `ddev`, `dev_ip`, `dev_name`, `dev_type`, `dip`, `dipv6`, `dmac`, `dport`, `index`, `password`, `proto`, `recorder`, `retcode`, `retmsg`, `sdev`, `sid`, `sip`, `sipv6`, `smac`, `sport`, `time`, `username`, `vendor`, `version`, `vid` |
| `topas_ips_audit_file` | `application`, `ddev`, `dev_ip`, `dev_name`, `dev_type`, `dip`, `dipv6`, `direction`, `dmac`, `dport`, `file`, `filesize`, `filetype`, `index`, `md5`, `proto`, `recorder`, `sdev`, `sid`, `sip`, `sipv6`, `smac`, `sport`, `time`, `vendor`, `vid` |
| `topas_ips_audit_ftp` | `cmd`, `ddev`, `dev_ip`, `dev_name`, `dev_type`, `dip`, `dipv6`, `dmac`, `dport`, `file`, `index`, `proto`, `recorder`, `ret`, `ret_code`, `sdev`, `sid`, `sip`, `sipv6`, `smac`, `sport`, `time`, `user`, `vendor`, `vid` |
| `topas_ips_audit_ldap` | `ddev`, `dev_ip`, `dev_name`, `dev_type`, `dip`, `dipv6`, `dmac`, `dport`, `index`, `password`, `proto`, `recorder`, `sdev`, `sid`, `sip`, `sipv6`, `smac`, `sport`, `time`, `username`, `vendor`, `version`, `vid` |
| `topas_ips_audit_nfs` | `ddev`, `deal_size`, `dev_ip`, `dev_name`, `dev_type`, `dip`, `dipv6`, `dmac`, `dport`, `file_name`, `file_size`, `index`, `nfs_op`, `nfs_proc`, `nfs_version`, `operation`, `proto`, `recorder`, `result`, `sdev`, `sid`, `sip`, `sipv6`, `smac`, `sport`, `time`, `vendor`, `vid` |
| `topas_ips_audit_rdp` | `ddev`, `dev_ip`, `dev_name`, `dev_type`, `dip`, `dipv6`, `dmac`, `dport`, `index`, `password`, `proto`, `recorder`, `sdev`, `sid`, `sip`, `sipv6`, `smac`, `sport`, `time`, `username`, `vendor`, `vid` |
| `topas_ips_audit_smb` | `ddev`, `deal_size`, `dev_ip`, `dev_name`, `dev_type`, `dip`, `dipv6`, `dmac`, `dport`, `file_name`, `file_size`, `host_name`, `index`, `operation`, `proto`, `recorder`, `result`, `sdev`, `session_id`, `sid`, `sip`, `sipv6`, `smac`, `smb_cmd`, `smb_version`, `sport`, `time`, `tree_id`, `user_name`, `vendor`, `vid` |
| `topas_ips_virus` | `app`, `app_pro`, `appendix`, `ddev`, `dev_ip`, `dev_name`, `dev_type`, `dgeo`, `dip`, `dipv6`, `direction`, `dmac`, `dport`, `file`, `filesize`, `filetype`, `index`, `level`, `md5`, `method`, `msg`, `op`, `proto`, `recorder`, `repeat`, `rule`, `sdev`, `sgeo`, `sha1`, `sid`, `sip`, `sipv6`, `smac`, `sport`, `sub_type`, `time`, `type`, `vendor`, `vid` |

## 逐条解析状态

| 样本行 | 状态 | 字段数 | 错误 |
| ---: | --- | ---: | --- |
| 1 | `OK` | 47 |  |
| 2 | `OK` | 39 |  |
| 3 | `OK` | 26 |  |
| 4 | `OK` | 25 |  |
| 5 | `OK` | 28 |  |
| 6 | `OK` | 31 |  |
| 7 | `OK` | 23 |  |
| 8 | `OK` | 22 |  |
| 9 | `OK` | 28 |  |
