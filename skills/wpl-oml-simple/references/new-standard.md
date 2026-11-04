# SDM2 简单版输出契约

业务输出须符合本目录 `schemas/sdm-event-behavior-kafka.schema.json`。每条事件有 `meta`、`event_kind=behavior`、`behavior`。业务时间只写 `meta.occur_time`，是源时间换成的 Unix 毫秒。不写顶层 `attacker_entity`、`victim_entity`、`attacker_ip`、`victim_ip`、`occur_time` 和 `event_id`。源地址和目的地址在 `subject`/`object` 的 `endpoint` 上，采集地址不是这对端点。

简单版只表达日志里已经写明的事实，不补地理位置，也不补资产。

## 端点

有源地址和目的地址时写 `subject` 与 `object`，实体类型为 `endpoint`。端点对象只包含日志中实际存在的这三项：

| 位置 | 来源字段 |
| --- | --- |
| `subject.endpoint.ip` | `sip`、`src_ip`、`srcip`、`source_ip`、`srcaddr`、`i_srcip`、`client_ip`、`remote_addr` |
| `subject.endpoint.port` | `sport`、`src_port`、`srcport`、`source_port`、`i_srcport` |
| `subject.endpoint.mac` | `smac`、`src_mac`、`srcmac`、`s_srcmac` |
| `object.endpoint.ip` | `dip`、`dst_ip`、`dstip`、`dest_ip`、`destination_ip`、`dstaddr`、`i_dstip`、`server_ip` |
| `object.endpoint.port` | `dport`、`dst_port`、`dstport`、`dest_port`、`destination_port`、`i_dstport` |
| `object.endpoint.mac` | `dmac`、`dst_mac`、`dstmac`、`s_dstmac` |

WPL 用 `ip@` 捕获地址，OML 直接 `read` 到 `endpoint.ip`。`ref_id` 需要命名绑定时，只用一个临时值：

```oml
__sip = read(i_srcip);
__subject_ref_id = fmt("endpoint::{__sip}", @__sip);
```

端口和 MAC 不先抽成 `__`。`dev_ip`、设备编号和采集地址不写入这对端点。没有对应来源字段时，不写该键，也不写空对象。

## 协议与其余标准位

`proto`、`i_ipproto`、`ip_proto` 写入 `facets.network.protocol`。`app`、`application`、`s_protocol`、`s_application` 写入 `facets.network.application_protocol`。值保持日志原样，数字协议号不改成协议名。同类多个字段时，只提升名称最直接的一个。

`meta.source_record.log_type` 读取注解 `log_type`，`log_name` 读取注解 `log_desc`。来源日志编号有独立字段时写入 `log_id`。`instance_id` 只读取平台 `wp_src_ip`。

业务时间来自日志里的时间字段。日期时间文本在 WPL 用 `time@字段`，Unix 秒或毫秒时间戳用 `time_timestamp@字段`。OML 写成 `pipe read(字段) | Time::to_ts_zone(时区, ms)`，结果只赋给 `meta.occur_time`。`digit` 提取的数字不能做这个转换。无时区的本地时间按东八区，Unix 时间戳按时区 `0`。

告警名称、规则编号、原始严重度和原文结论可以写入 `observation.assertion` 的 `title`、`rule`、`severity`、`conclusion`。断言到此为止，不复制端点，不生成 `attacker`/`victim` 数组。没有成功、失败、放行或拒绝证据时，`behavior.outcome` 为 `unknown`。

## 不写的内容

以下内容不属于简单版，生成结果里不能出现：

- `geo` 对象，以及 `country`、`province`、`city`、`latitude`、`longitude` 这些由查询得到的地理属性
- `asset_id`、`asset_name`、`asset_type`、`system`、`organization`
- `intranet_replace`、`ip_to_biguint`、`access_direct`
- `from geo.`、`from asset.` 查询

日志自带的城市编号、地理文本、评分和资产名称原样进入 `extensions.source_private`。

没有父进程或脚本引擎等真实承载关系时，整段省略 `carriers`。`extensions.source_private` 只保存还没有被端点、协议、时间或断言使用的来源字段。

隔离样例的租户是 `local-test-tenant`。日志没有租户字段时使用这个值，不写其他租户常量。

## HTTP 访问记录

| 位置 | 来源字段 |
| --- | --- |
| `facets.http.request.method` | `request_method`、`method` |
| `facets.http.request.host` | `host` |
| `facets.http.request.user_agent` | `http_user_agent`、`user_agent` |
| `facets.http.request.referer` | `http_referer`、`referer` |
| `facets.http.response.status_code` | `status`、`status_code` |

`behavior.layer=application`，`type=read`，`outcome=observed`（HTTP 状态不是处置结果证据）。URI、协议版本、字节数、`ident`、`remote_user` 等目录没有位置的字段进入 `extensions.source_private`。占位值 `-` 保持原样。
