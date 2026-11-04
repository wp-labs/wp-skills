# WPL 解析字段汇总：`leadsec`

> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。

- WPL：`models/wpl/leadsec/parse.wpl`
- 样本：`data/in_dat/leadsec/gen.dat`
- 样本 SHA-256：`7fa6c333e981afdc652dabaa6077117ac30de3300a9deeae3b3fe47d51832f87`（用于保证重复生成结果可复核）
- 输入：19 条；逐条解析成功：19；失败：0；未运行：0

## 字段汇总

| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |
| --- | --- | ---: | --- | --- |
| `act` | `chars` | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 16, 17, 18 | add；del；set | 是 |
| `action` | `chars` | 1, 14, 19 | drop；丢弃 | 是 |
| `app` | `chars` | 1, 14, 19 | HTTP | 是 |
| `date` | `time` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 | 2026-09-02T11:00:00；2026-09-02T09:37:35；2026-09-02T09:32:26 | 是 |
| `destaddr` | `chars` | 1, 14, 15, 19 | 119.84.71.211；211.152.122.22；172.168.1.102 | 是 |
| `destport` | `chars` | 1, 14, 15, 19 | 80；25；61795 | 是 |
| `destregion` | `chars` | 1, 14, 19 | CN-中国；英国 | 是 |
| `devid` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 | 0；1 | 是 |
| `dname` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 | Themis；themis | 是 |
| `dsp_msg` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 18, 19 | 检测到攻击: sina_alert; 类型: UserDefine；add av policy；del av policy | 是 |
| `eventdetails` | `chars` | 1, 14, 19 | /1245758104/50/1300244013/0；/?yyy=zz%0aand%0dxxx=1；病毒库/病毒/avExample5.exe.a | 是 |
| `eventname` | `chars` | 1, 14, 15, 19 | UserDefine sina_alert；跨站脚本攻击；隔离文件 : email_2012_2_26_3_23_14_483926.eml | 是 |
| `eventtype` | `chars` | 1, 14, 15, 19 | IPS；WAF；病毒隔离 | 是 |
| `from` | `chars` | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 17, 18 | 1.1.1.1；---- | 是 |
| `fwlog` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 | 0 | 是 |
| `if` | `chars` | 1, 14, 19 | 市场部； | 是 |
| `info` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 | ips；av；event | 否 |
| `logtype` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 | 16；9；29 | 是 |
| `mod` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 | ips；av；Web应用防护 | 是 |
| `name` | `chars` | 2, 3, 4, 7, 8, 9 | test | 否 |
| `obj` | `chars` | 5, 6 | 端口服务；service | 否 |
| `pri` | `ignore` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 | {} | 否 |
| `protocol` | `chars` | 1, 14, 15, 19 | TCP；SMTP | 是 |
| `repeated` | `chars` | 1, 14, 19 | 1 | 是 |
| `result` | `chars, digit` | 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 16, 17, 18 | 0；成功；失败 | 是 |
| `severity` | `chars` | 1, 14, 19 | 1；中；高 | 是 |
| `source_pri` | `digit` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 | 4；5 | 是 |
| `srcaddr` | `chars` | 1, 14, 15, 19 | 10.1.5.200；172.16.189.128；2.2.2.200 | 是 |
| `srcport` | `chars` | 1, 14, 15, 19 | 56085；3746；4026 | 是 |
| `srcregion` | `chars` | 1, 14, 19 | HOST；美国 | 是 |
| `type` | `chars` | 7, 8, 9 | signature | 否 |
| `user` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16, 19 | ；administrator；root | 是 |
| `ver` | `chars` | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19 | 0.3.0 | 是 |

## WPL rule 字段声明

| rule | 捕获字段 |
| --- | --- |
| `leadsec_av` | `action`, `app`, `date`, `destaddr`, `destport`, `destregion`, `devid`, `dname`, `dsp_msg`, `eventdetails`, `eventname`, `eventtype`, `from`, `fwlog`, `if`, `logtype`, `mod`, `protocol`, `repeated`, `severity`, `source_pri`, `srcaddr`, `srcport`, `srcregion`, `user`, `ver` |
| `leadsec_ips` | `action`, `app`, `date`, `destaddr`, `destport`, `destregion`, `devid`, `dname`, `dsp_msg`, `eventdetails`, `eventname`, `fwlog`, `if`, `logtype`, `protocol`, `repeated`, `severity`, `source_pri`, `srcaddr`, `srcport`, `srcregion`, `user` |
| `leadsec_vh` | `act`, `date`, `devid`, `dname`, `dsp_msg`, `fwlog`, `logtype`, `mod`, `result`, `source_pri`, `user`, `ver` |
| `leadsec_vq` | `action`, `date`, `destaddr`, `destport`, `devid`, `dname`, `eventname`, `eventtype`, `fwlog`, `logtype`, `mod`, `protocol`, `source_pri`, `srcaddr`, `srcport`, `ver` |
| `leadsec_waf` | `action`, `app`, `date`, `destaddr`, `destport`, `destregion`, `devid`, `dname`, `dsp_msg`, `eventdetails`, `eventname`, `fwlog`, `if`, `logtype`, `protocol`, `repeated`, `severity`, `source_pri`, `srcaddr`, `srcport`, `srcregion`, `user` |

## 逐条解析状态

| 样本行 | 状态 | 字段数 | 错误 |
| ---: | --- | ---: | --- |
| 1 | `OK` | 27 |  |
| 2 | `OK` | 16 |  |
| 3 | `OK` | 16 |  |
| 4 | `OK` | 16 |  |
| 5 | `OK` | 16 |  |
| 6 | `OK` | 16 |  |
| 7 | `OK` | 17 |  |
| 8 | `OK` | 17 |  |
| 9 | `OK` | 17 |  |
| 10 | `OK` | 15 |  |
| 11 | `OK` | 15 |  |
| 12 | `OK` | 15 |  |
| 13 | `OK` | 15 |  |
| 14 | `OK` | 27 |  |
| 15 | `OK` | 17 |  |
| 16 | `OK` | 14 |  |
| 17 | `OK` | 14 |  |
| 18 | `OK` | 14 |  |
| 19 | `OK` | 27 |  |
