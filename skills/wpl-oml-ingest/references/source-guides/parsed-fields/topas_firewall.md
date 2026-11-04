# WPL 解析字段汇总：`topas_firewall`

> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。

- WPL：`models/wpl/topas_firewall/parse.wpl`
- 样本：`data/in_dat/topas_firewall/gen.dat`
- 样本 SHA-256：`ae66a78e362a4ed30d753b01f1b7a427c949e7cf60895d53f254098edf1450d7`（用于保证重复生成结果可复核）
- 输入：4 条；逐条解析成功：4；失败：0；未运行：0

## 字段汇总

| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |
| --- | --- | ---: | --- | --- |
| `action` | `chars` | 3, 4 | accept；允许 | 是 |
| `appname` | `chars` | 3, 4 | unknown | 是 |
| `description` | `chars` | 1, 2 | login success；登录成功 | 是 |
| `dev` | `chars` | 1, 2, 3, 4 | TopsecOS；TopsecOS_180 | 是 |
| `dport` | `chars` | 3, 4 | 12222；1534 | 是 |
| `dst` | `chars` | 3, 4 | 10.105.136.180；192.168.105.255 | 是 |
| `id` | `chars` | 1, 2, 3, 4 | NGTOS | 是 |
| `index` | `chars` | 1, 2, 3, 4 | 2010；1050 | 是 |
| `method` | `chars` | 1, 2 | Serial；WEBUI | 是 |
| `op` | `chars` | 1, 2 | local login；本地认证 | 是 |
| `policyid` | `chars` | 3, 4 | 15435 | 是 |
| `policyname` | `chars` | 3, 4 | fw412144024 | 是 |
| `pri` | `chars` | 1, 2, 3, 4 | 6 | 是 |
| `protoname` | `chars` | 3, 4 | UDP | 是 |
| `recorder` | `chars` | 1, 2, 3, 4 | admin；ac | 是 |
| `result` | `chars` | 1, 2 | success；成功 | 是 |
| `sport` | `chars` | 3, 4 | 5246；1534 | 是 |
| `src` | `chars` | 1, 2, 3, 4 | 127.0.0.1；192.168.105.156；192.168.105.176 | 是 |
| `time` | `time` | 1, 2, 3, 4 | 2026-09-02T11:00:00 | 是 |
| `type` | `chars` | 1, 2, 3, 4 | admin；管理员日志；ac | 是 |
| `user` | `chars` | 1, 2, 3, 4 | superman；unknown | 是 |
| `version` | `chars` | 1, 2, 3, 4 | V3.2294.23037_NGFW.1_R；V3.2294.23041_NGFW.1_R | 是 |
| `vsid` | `chars` | 1, 2, 3, 4 | 0 | 是 |
| `vsys_name` | `chars` | 3, 4 | root_vsys | 是 |

## WPL rule 字段声明

| rule | 捕获字段 |
| --- | --- |
| `topas_firewall_ac` | `action`, `appname`, `dev`, `dport`, `dst`, `id`, `index`, `policyid`, `policyname`, `pri`, `protoname`, `recorder`, `sport`, `src`, `time`, `type`, `user`, `version`, `vsid`, `vsys_name` |
| `topas_firewall_admin` | `description`, `dev`, `id`, `index`, `method`, `op`, `pri`, `recorder`, `result`, `src`, `time`, `type`, `user`, `version`, `vsid` |

## 逐条解析状态

| 样本行 | 状态 | 字段数 | 错误 |
| ---: | --- | ---: | --- |
| 1 | `OK` | 15 |  |
| 2 | `OK` | 15 |  |
| 3 | `OK` | 20 |  |
| 4 | `OK` | 20 |  |
