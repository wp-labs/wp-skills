# WPL/OML 通用语法

WPL 的类型、格式、分隔符、预处理、函数、各种日志形态的现成写法和失败排查，全部见 `wpl-language.md`（wparse 0.30.0 实测）。写 WPL 前先读它，不要凭记忆写，更不要先上 `chars_replace`。

速记：

- 先判断形态：JSON、KV（默认逗号分隔，空格等必须显式写 `\s`）、syslog 头、CLF 访问日志（`time/clf:名<[,]>`、字段名后 `"`）、转义文本（`|unquote/unescape|`）、容器 JSON 内嵌文本（`take | json_unescape() | chars_replace | (...)`）。
- 字段类型必须适合所有取值：可能是 `-`、空串或非标准文本时用 `chars`；要换算的时间用 `time`、`time/clf`、`time_timestamp`，不用 `digit`。
- 消息正文在末位时写 `chars:msg\0`，否则只取第一个词。
- 不支持的类型：`domain`、`email`、`url`、`obj`。

## OML

```oml
name : source_kind_event
rule : source_kind/event
---
__now = Now::time();
__occur_time = pipe read(event_time) | Time::to_ts_zone(8, ms);
__sip = read(i_srcip);
__dip = read(i_dstip);
__subject_ref_id = fmt("endpoint::{__sip}", @__sip);
__object_ref_id = fmt("endpoint::{__dip}", @__dip);
meta = object {
    schema_version = chars("2.0");
    tenant_id = chars("local-test-tenant");
    event_id = read(wp_event_id);
    occur_time = read(__occur_time);
    ingest_time = pipe @__now | Time::to_ts_ms;
    parse_time = pipe @__now | Time::to_ts_ms;
    mapping_id = chars("source_kind_event_v1");
    source_record = object {
        log_id = read(event_id);
        log_type = read(log_type);
        log_name = read(log_desc);
    };
};
event_kind = chars(behavior);
behavior = object { layer = chars(network); type = chars(flow); outcome = chars(unknown); };
subject = object {
    ref_id = read(__subject_ref_id);
    entity_type = chars(endpoint);
    endpoint = object { ip = read(i_srcip); port = read(i_srcport); mac = read(s_srcmac); };
};
object = object {
    ref_id = read(__object_ref_id);
    entity_type = chars(endpoint);
    endpoint = object { ip = read(i_dstip); port = read(i_dstport); mac = read(s_dstmac); };
};
facets = object { network = object { protocol = read(i_ipproto); application_protocol = read(s_protocol); }; };
```

示例对应的 WPL 是 `kvarr(time@event_time, chars@event_id, ip@i_srcip, digit@i_srcport, chars@s_srcmac, ip@i_dstip, digit@i_dstport, chars@s_dstmac, chars@i_ipproto, chars@s_protocol)\s`。

要点：

- 时间字段在 WPL 用时间类型（`time`、`time/clf`、`time_timestamp`…），OML 才能 `Time::to_ts_zone`。`digit` 提取的数字不能换算。
- `__sip`/`__dip` 只服务于 `fmt`。端点上的地址、端口和 MAC 直接 `read`。
- 端点不写地理或资产属性。没有载体时不写 `carriers`。
- 不写顶层 `attacker_entity`、`victim_entity`、`attacker_ip`、`victim_ip`、`occur_time` 和 `event_id`。
- 只有客户端地址、没有服务端地址时，只写 `subject`，不构造 `object`。
- `wpadm check --what oml` 不证明实际 OML 可加载，须以 `wparse batch` 和四路输出为准。
