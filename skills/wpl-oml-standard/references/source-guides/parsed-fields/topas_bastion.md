# WPL 解析字段汇总：`topas_bastion`

> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。

- WPL：`models/wpl/topas_bastion/parse.wpl`
- 样本：`data/in_dat/topas_bastion/gen.dat`
- 样本 SHA-256：`2b6e7951ae643a43c65e4e076d4f2375f2bedf0fb143d781d74bef40f5f2c192`（用于保证重复生成结果可复核）
- 输入：6 条；逐条解析成功：6；失败：0；未运行：0

## 字段汇总

| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |
| --- | --- | ---: | --- | --- |
| `account` | `chars` | 1, 2, 3, 4, 5, 6 | admin | 是 |
| `dev_ip` | `chars` | 1, 2, 3, 4, 5, 6 | 11.0.27.5 | 是 |
| `dev_name` | `chars` | 1, 2, 3, 4, 5, 6 | NSAG | 是 |
| `dev_type` | `chars` | 1, 2, 3, 4, 5, 6 | 31 | 是 |
| `dev_ver` | `chars` | 1, 2, 3, 4, 5, 6 | v3.262209.30518_SAG.1；v3.262209.30523_SAG.1 | 是 |
| `msg` | `chars` | 1, 2, 3, 4, 5, 6 | 用户登录；访问资产；触发会话审批规则 | 是 |
| `name` | `chars` | 1, 2, 3, 4, 5, 6 | 用户登录；单点登录；运维审批 | 是 |
| `oper` | `chars` | 1, 2, 3, 4, 5, 6 | login；sso；add | 是 |
| `oper_result` | `chars` | 1, 2, 3, 4, 5, 6 | 成功 | 是 |
| `origin_log_type` | `chars` | 1, 2, 3, 4, 5, 6 | 110399；110199 | 是 |
| `pri` | `chars` | 1, 2, 3, 4, 5, 6 | 6；5 | 是 |
| `src_ip` | `chars` | 1, 2, 3, 4, 5, 6 | 11.0.27.5； | 是 |
| `time` | `time` | 1, 2, 3, 4, 5, 6 | 2026-09-02T13:54:15；2026-09-02T14:21:55；2026-09-02T16:57:30 | 是 |
| `vsys_id` | `chars` | 1, 2, 3, 4, 5, 6 |  | 是 |
| `vsys_name` | `chars` | 1, 2, 3, 4, 5, 6 | default | 是 |

## WPL rule 字段声明

| rule | 捕获字段 |
| --- | --- |
| `topas_bastion_log` | `account`, `dev_ip`, `dev_name`, `dev_type`, `dev_ver`, `msg`, `name`, `oper`, `oper_result`, `origin_log_type`, `pri`, `src_ip`, `time`, `vsys_id`, `vsys_name` |

## 逐条解析状态

| 样本行 | 状态 | 字段数 | 错误 |
| ---: | --- | ---: | --- |
| 1 | `OK` | 15 |  |
| 2 | `OK` | 15 |  |
| 3 | `OK` | 15 |  |
| 4 | `OK` | 15 |  |
| 5 | `OK` | 15 |  |
| 6 | `OK` | 15 |  |
