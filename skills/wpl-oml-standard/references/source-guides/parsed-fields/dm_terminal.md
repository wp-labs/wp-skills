# WPL 解析字段汇总：`dm_terminal`

> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。

- WPL：`models/wpl/dm_terminal/parse.wpl`
- 样本：`data/in_dat/dm_terminal/gen.dat`
- 样本 SHA-256：`84e6fba57f9ecf1d480551fa9ea8811f221ca871cc60b318bce06443de062e4e`（用于保证重复生成结果可复核）
- 输入：6 条；逐条解析成功：6；失败：0；未运行：0

## 字段汇总

| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |
| --- | --- | ---: | --- | --- |
| `alarm` | `chars` | 1, 2, 3, 4, 5, 6 | 1 | 是 |
| `auth_name` | `chars` | 3, 4 | test | 是 |
| `authtype` | `chars` | 3 | 本地认证 | 是 |
| `details` | `chars` | 1, 2, 3, 4, 5, 6 | 交换机[10.1.100.2]的端口[FastEthernet1/0/9]发生DOWN操作；终端[10.1.100.2-E0:50:8B:3D:BC:5B]注册成功；用户[test]认证成功 | 是 |
| `devid` | `chars` | 1, 2, 3, 4, 5, 6 | 7bb0851bcb4cdfec3a5fcc662bdbad5e | 是 |
| `event_class_id` | `chars` | 1, 2, 3, 4, 5, 6 | 0x0100；0x0200；0x0300 | 是 |
| `event_id` | `chars` | 1, 2, 3, 4, 5, 6 | 0x0501；0x0201；0x0301 | 是 |
| `ip` | `chars` | 5 | 11.0.27.5 | 是 |
| `ipaddr` | `chars` | 1, 2, 3, 4 | 11.0.27.5 | 是 |
| `level` | `chars` | 1, 2, 3, 4, 5, 6 | 5 | 是 |
| `macaddr` | `chars` | 2, 5 | E0:50:8B:3D:BC:5B | 是 |
| `name` | `chars` | 1, 2, 5 | 思科交换机；LI-PC；NAT设备 | 是 |
| `port_name` | `chars` | 1 | FastEthernet1/0/9 | 是 |
| `time` | `time` | 1, 2, 3, 4, 5, 6 | 2026-09-02T03:00:00 | 是 |

## WPL rule 字段声明

| rule | 捕获字段 |
| --- | --- |
| `dm_terminal_log` | `action`, `alarm`, `auth_name`, `authtype`, `class`, `details`, `devid`, `devip`, `event`, `event_class_id`, `event_id`, `ip`, `ipaddr`, `level`, `log_id`, `macaddr`, `msg`, `name`, `port_name`, `result`, `time`, `timestamp`, `type`, `user` |

## 逐条解析状态

| 样本行 | 状态 | 字段数 | 错误 |
| ---: | --- | ---: | --- |
| 1 | `OK` | 10 |  |
| 2 | `OK` | 10 |  |
| 3 | `OK` | 10 |  |
| 4 | `OK` | 9 |  |
| 5 | `OK` | 10 |  |
| 6 | `OK` | 7 |  |
