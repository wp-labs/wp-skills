# WPL 形态速查

从真实 `models/wpl` 样本归纳。先对表，再写规则。不要到用户工程里找同类规则。

判别管道一律贴在 `json(...)` 或 `kvarr(...)` 后面。`#[tag(..., copy_event_parse(rule: "raw_log/raw_log"))]` 写在 package 内、rule 上一行。`wpl-check` 检查时去掉注解。

被遮盖或含 `xxx` 的地址用 `chars` / `array/chars`。列表地址用 `array/chars`，不要用裸 `array`。

## 1. 纯 JSON

样本：`{` 开头。如 360、天擎、腾讯云/CWP、深信服探针、API 访问日志。

```
( json( 类型@键, ... ) | f_chars_has(区分键, 值) )
```

多种类型用不同 rule + `f_chars_has` / `f_chars_in`。样本没有但常见的键也声明。

## 2. 逗号 KV

样本：`logType=YAB_..., time=..., user=admin`。如奇安信堡垒机。

```
( kvarr( chars@logType, time@time, chars@user, ... ) | f_chars_has(logType, YAB_SYSTEM_LOGIN_LOG) )
```

默认按逗号分对。空格分对才写 `\s`。

## 3. 空格 KV / 引号 KV

样本：`vendor="Topsec" time="..." client_ip="1.2.3.4"` 或 `devid="..." time=1769... name="思科交换机"`。如天融信系列、北信源。

```
( kvarr( chars@vendor, time@time, ip@client_ip, ... )\s | f_chars_has(recorder, waf) )
```

## 4. Syslog + 逗号 KV

样本：`<174>2026-02-03T16:55:13.733618+08:00 localhost 3212501 logType=YAB_..., time=...`

```
( _:pri<<,>>, time_3339:syslog_time, chars:host, chars:pid,
  kvarr( chars@logType, time@time, ... ) | f_chars_has(logType, 值) )
```

RFC3339 用 `time_3339`。传统 `Jan 23 11:00:00` 用 `time`。

## 5. Syslog + 空格 KV

样本：`<157>ips: devid=0 date="..." dname=Themis logtype=16`。如网御。

```
( _:pri<<,>>, chars:info\:, kvarr( @devid, time@date, ... )\s | f_chars_has(mod, ips) )
```

`\:` 吃掉 `ips:` 这类模块前缀。

## 6. Syslog + 竖线 KV

样本：`<14>Nov 28 14:37:53 host qax.ngsoc: name=漏洞|timestamp=...|srcIp=["10.1.1.1"]`

```
( digit:pri<<,>>, time:syslog_time, _, symbol(qax.ngsoc:) ),
( kvarr( chars@name, time@timestamp, array/chars@srcIp, ... ){\|(\S=)} )
```

`{\|(\S=)}` 表示用 `|` 分对。`symbol` 只标稳定产品词，不取引号。

## 7. Syslog + JSON

样本：`<30>1 2026-09-02T16:09:52+08:00 host /app/luigi 7 safeline_event - {"src_ip":...}`。如雷池。

```
( _:pri<<,>>, 6*_, symbol(-), json( ip@src_ip, digit@src_port, ... ) )
```

跳过 5424 中间段，用 `symbol` 对准 JSON 前的稳定标记。

## 8. Syslog + 类型词 + JSON / JSON 数组

样本：`<165>Jun 30 04:04:09 guest EDR.[2311333]: anti_bfa : [{...}]` 或 `SVPN-USR[23977]: {"id":...}`。如深信服 EDR/VPN。

```
( _:pri<<,>>, time:access_time, 2*_, symbol(anti_bfa), _ ),
( chars\[ ),
( json( @_id, time_timestamp@found_time, ... ) )
```

VPN 用户日志：`symbol(SVPN-USR), _\:,` 再接 `json(...)`。`symbol` 用来路由类型，不要拆引号。

## 9. 容器 JSON 包一层原文

样本：`{"date":..., "filename":"...", "log":"<内层>"}`。如 host audit、Suricata EVE、容器 stdout。

内层是 JSON 字符串：

```
( json( time_timestamp@date, chars@filename, chars@log:inner, ... )
  | take(inner) | json_unescape() | ( json( ... ) | f_chars_has(event_type, alert) ) )
```

内层是访问日志文本：

```
( json( ... chars@log:body ... ) | take(body) | json_unescape() | (
    ip:sip, 2*_, time:timestamp<[,]>, chars:request", digit:status, digit:size, chars:referer", http/agent", _, ) )
```

内层是 audit `key=value`：`take(inner) | json_unescape()` 后再 `kvarr(...)\s`。不要对普通文本用 `json_unescape` 以外的清洗；只有样本证明有额外转义时才再套一层。

## 10. 访问日志（CLF）

样本：`10.1.1.1 - - [20/Oct/2026:18:54:57 +0800] "GET / HTTP/1.1" 200 12 "-" "Mozilla/..." "-"`

```
( ip:sip, 2*_, time:timestamp<[,]>, chars:request", digit:status, digit:size, chars:referer", http/agent", _, )
```

普通引号：带引号字段名后加 `"`。转义引号 `\"...\"`：规则体第一行 `|unquote/unescape|`，最后一个引号字段不再写 `"`。非浏览器 UA 改 `chars:user_agent"`。

## 11. Syslog 5424 结构化（少见）

样本：`<134>1 2026-10-23T03:58:26Z - warp-ztna-audit - msgid [warp@32473 k="v"] ...`

先用 `_:pri<<,>>` 和 `N*_` / `chars` 跳到稳定标记或 JSON；有 JSON 体再 `json(...)`。不要一上来按空格硬拆全部 5424 头。

## 选法

1. 第一个非空字符是 `{` → 1。
2. 以 `<数字>` 开头 → 看后面是 JSON、逗号 KV、空格 KV、竖线 KV、类型词，对应 4–8。
3. `key="value"` 空格分隔 → 3。
4. `key=value,key=value` → 2。
5. 外层 JSON 里还有 `log`/`MESSAGE` 字符串 → 9。
6. `ip - - [时间]` → 10。
7. 字段间是 `|!` 等自定义分隔符 → 12。
8. 拿不准的字段用 `chars`。

## 12. 自定义多字符分隔符（如 `|!`）

样本：`<14>2025-03-20 10:41:38|!secevent|!10.100.10.10|!{"eventKey":"...","brief":"Web弱口令",...}`

```
(
    _:pri<<,>>,
    time:syslog_time{|!},
    chars:log_type{|!},
    ip:device_ip{|!},
    json(
        chars@eventKey,
        chars@brief,
        digit@threat_level,
        ip@src_ip,
        ip@dst_ip,
        time_timestamp@log_time
    ) | f_chars_has(brief, Web弱口令)
)
```

- 多字符或特殊分隔符写成 `{分隔符}`，直接写 `{|!}`。**不要写 `\|!`**（`\|` 只能表示单字符竖线，后面的 `!` 会让检查报 invalid symbol）。
- 跳过前几段可写 `3*_{|!}`。已实测通过。

## 过滤函数的边界

- `f_chars_has(字段, 值)` 是**整值相等**，不是子串包含。不要写 `f_chars_has(event_evidence, 登录成功)` 去匹配一段长文本里的片段，会整条不命中。
- 判别只用稳定、取值固定的字段（如 `brief`、`type`、`log_type`）。需要“登录成功”这类细分时，先取字段，不在 WPL 里过滤，在 OML 里用 `match` 判断。

## 注解与格式

- 注解写成**一行**：`#[tag(log_desc: "中文名", log_type: "类型"), copy_event_parse(rule: "raw_log/raw_log")]`。`copy_event_parse` 是和 `tag(...)` 并列的第二项，不能写进 `tag(...)` 括号里。
- `wpl-check` 不认注解，检查时整行去掉。
- 交付的 WPL 必须多行缩进：`package`、`rule`、`(` 各占一行，每个字段一行，4 空格缩进。禁止把整条规则压成一行。
