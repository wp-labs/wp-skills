# WPL 解析字段汇总：`dm_fired_alerts`

> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。

- WPL：`models/wpl/dm_fired_alerts/parse.wpl`
- 样本：`data/in_dat/dm_fired_alerts/gen.dat`
- 样本 SHA-256：`7ecfba8981db31ad2fbb653749e37e43a75de95e974050a6616dad57fbc172c4`（用于保证重复生成结果可复核）
- 输入：1 条；逐条解析成功：1；失败：0；未运行：0

## 字段汇总

| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |
| --- | --- | ---: | --- | --- |
| `ACTION_ID` | `chars` | 1 | a016e3ec83cf2b680183d05073b5007b | 是 |
| `ACTION_NAME` | `chars` | 1 | 数据归集子系统-数据不可达 | 是 |
| `APP_NAME` | `chars` | 1 | isoc | 是 |
| `CATEGORY` | `chars` | 1 | 故障告警 | 是 |
| `CONTENT` | `chars` | 1 | 数据归集子系统-数据不可达:上次收数时间为18.12天以前 | 是 |
| `ID` | `chars` | 1 | a016e3ec8585b5680185fc1cb6570143 | 是 |
| `LATEST_TIME` | `time` | 1 | 2026-09-02T06:00:18 | 是 |
| `LEVEL` | `digit` | 1 | 1 | 是 |
| `NAME` | `chars` | 1 | 该数据源24小时未更新 | 是 |
| `RECORDING_TIME` | `time` | 1 | 2026-09-02T06:00:18.261 | 是 |
| `SOURCE_SCHEMA` | `chars` | 1 | ARCANA | 是 |
| `SOURCE_TABLE` | `chars` | 1 | FIRED_ALERTS | 是 |
| `STATUS` | `digit` | 1 | 1 | 是 |
| `warp_parse_table` | `chars` | 1 | FIRED_ALERTS | 否 |

## WPL rule 字段声明

| rule | 捕获字段 |
| --- | --- |
| `dm_fired_alerts` | `CREATE_TIME`, `EARLIEST_TIME`, `LATEST_TIME`, `LEVEL`, `RECORDING_TIME`, `STATUS`, `UPDATE_TIME` |

## 逐条解析状态

| 样本行 | 状态 | 字段数 | 错误 |
| ---: | --- | ---: | --- |
| 1 | `OK` | 14 |  |
