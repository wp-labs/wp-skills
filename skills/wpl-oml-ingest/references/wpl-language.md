# WPL 语言手册（wparse 0.30.0 实测）

依据官方文档 <https://docs.warpparse.ai/beta/zh/10-user/03-wpl/> 与本机 `wparse 0.30.0` 的 debug parse 实测。标 **实测** 的条目与文档不同或文档没写，以实测为准。目标是每种日志都有一条短而稳的写法，不靠清洗硬凑。

## 0. 工作方式

1. 先按第 2 节选形态和现成写法，不自创。
2. 写最小规则，用 runner 或 debug parse 确认命中，再逐段加字段。
3. 失败时按第 11 节排查，不叠加 `chars_replace`。
4. 每个字段的类型必须适合该字段**所有**取值（第 3 节），否则整条规则不命中。

## 1. 结构

```wpl
package 包名 {
    #[tag(log_desc: "描述", log_type: "稳定类型"), copy_event_parse(rule: "raw_log/raw_log")]
    rule 规则名 {
        |整行预处理|
        (字段列表) | 字段管道,
        (第二组) ...
    }
}
```

- 规则体 = 可选预处理 + 一个或多个组，组之间用逗号。
- 字段形式：`[N*]类型[(符号或子字段)][:名字][[n]][格式][分隔符][| 管道]`。顶层字段必须写类型；JSON/KV 子字段省略类型时是 `chars`。
- 字段必须命名（`类型:名字`），OML 才能 `read`。`_` 是忽略。
- 注解只有 `tag(k: "v")` 和 `copy_raw(name: "x")`，生产规则用 `copy_event_parse`。值含反斜杠时用原始字符串 `r#"C:\App"#`。

## 2. 按日志形态选写法

| 形态 | 写法 | 说明 |
| --- | --- | --- |
| 整行 JSON | `(json(类型@键:别名, ...))` | 第 8 节 |
| 整行 KV | `(kvarr(类型@键, ...)\s)` | 默认逗号分隔；其他分隔符必须显式写，第 9 节 |
| syslog 3164 + 文本 | `(_:pri<<,>>, 3*_, chars:host, chars:proc\:, chars:msg\0)` | 最后字段读到行尾必须 `\0` |
| syslog + JSON | `(_:pri<<,>>, 4*_, symbol(标记), _, json(...))` | `4*_` 跳过 月 日 时间 主机，标记是稳定类型词，`_` 跳过冒号 |
| syslog + KV | `(_:pri<<,>>, 3*_, chars:host, kvarr(...)\s)` | |
| CLF 访问日志 | 见 2.1 | |
| 反斜杠引号的访问日志 | `|unquote/unescape|` + 2.1 | 见 2.2 |
| 容器 JSON，内层 `log` 是文本 | 见 2.3 | |
| 逗号/竖线/分号/tab 分隔 | `(a, b, c)\,`、`\|`、`\;`、`\t` | 组级分隔符 |
| 固定前缀 + KV | `(chars:前缀, kvarr(...)\s)` | |
| 整行 Base64 / 十六进制 | `|decode/base64|`、`|decode/hex|` | 再按解码后的形态写 |
| 带 BOM 的 JSON | `|strip/bom|` | |
| 同一来源多种格式 | 每种格式一条 rule，用稳定字段区分 | `alt((..),(..))` 不可用 |

### 2.1 CLF 访问日志

```wpl
(
    ip:remote_addr,
    chars:ident,
    chars:remote_user,
    time/clf:access_time<[,]>,
    chars:request_line | (chars:request_method, chars:request_uri, chars:http_version),
    digit:status,
    digit:body_bytes_sent,
    chars:http_referer",
    chars:http_user_agent",
    chars:x_forwarded_for"
)
```

- 时间 `time/clf:名<[,]>` 一个字段收完日期、时间和时区。
- 带空格的引号值用字段名后的 `"`。请求行可整段取 `http/request:名"`，也可 `chars:名 | (...)` 拆开；容器字段本身不输出。
- `ip` 和 `digit` 遇到 `-` 会使整条规则失败（**实测**）。远端地址或字节数可能是 `-`（Apache 常见）时改 `chars`。
- UA 用 `chars`；`http/agent` 只认标准浏览器，遇到 `SafeLine-CE/v9` 之类会失败（**实测**）。
- 不关心 ident/用户时 `2*_`。

### 2.2 反斜杠引号 `\"`

```wpl
|unquote/unescape|
( ...同 2.1，最后一个引号字段不带 " ... )
```

`|unquote/unescape|` 还原 `\"`，同时吃掉行尾没有反斜杠的收尾 `"`。例：行尾 `\"-"` 处理后是 `"-`，没有闭合引号，所以最后一个字段写 `chars:名`，值保留前导引号（`"-`）。引号本来就是真引号时不要预处理，每个引号字段都写 `"`，值为 `-`。

### 2.3 容器 JSON 里的访问行

外层是 `{"date":..,"log":"...\\\"GET...\\\"...","host_ip":..}` 时：

```wpl
(
    json(time_timestamp@date, chars@log:access_log, ip@host_ip)
    | take(access_log) | json_unescape() | chars_replace("\\\"", "\"")
    | (ip:remote_addr, 2*_, time/clf:access_time<[,]>,
       chars:request_line | (chars:request_method, chars:request_uri, chars:http_version),
       digit:status, digit:body_bytes_sent, chars:http_referer", chars:http_user_agent", chars:extra_field)
)
```

**实测**：`json()` 取出的 `log` 仍带三道反斜杠。先 `json_unescape()` 剥一层，剩下 `\"`；`|unquote/unescape|` 是整行预处理，不能作用于字段，这里只能用一次 `chars_replace` 还原引号。再套一次 `json_unescape()` 会失败。这是唯一允许在访问行上使用 `chars_replace` 的场景。若用户只给内层文本行，直接用 2.1/2.2。

## 3. 类型

> **选类型原则**：不确定就用 `chars`（现有规则里 `chars` 约 1200 次、`digit` 345、`time` 181、`time_timestamp` 143、`ip` 100，`array`/`array/chars` 少量，其余极少）。
> 日常只用 `chars`、`digit`、`ip`、`time`/`time_timestamp`/`time/clf`、`array`；不要为了“语义”去用 `email`、`url`、`domain`（引擎不支持）或 `http/*`。
> 只有值一定存在且格式固定才用 `digit`/`ip`/`time`；可能是 `-`、空值或混合内容的一律 `chars`。


| 类别 | 类型 | 备注（实测） |
| --- | --- | --- |
| 基础 | `_`、`N*_`、`symbol(x)`、`peek_symbol(x)`、`bool`、`chars`、`digit`、`float`、`sn` | `digit` 取不到 `-`、空串、`1.5` 会截成 `1` |
| 时间 | `time`、`time/clf`、`time_3339`、`time_iso`、`time_2822`、`time_timestamp` | 见下表 |
| 网络与编码 | `ip`（IPv4/IPv6）、`ip_net`、`port`、`hex`、`base64` | `ip` 取不到 `-` 和空串；`hex` 输出统一带 `0x` 前缀；`base64` 字段会被解码，输出名固定为 `base64` |
| 结构 | `json`、`exact_json`、`bad_json`、`kvarr`、`array`、`array/digit`、`array/chars` | |
| HTTP | `http/request`、`http/status`、`http/method`、`http/agent` | `http/agent` 只认浏览器 UA |
| **不支持** | `domain`、`email`、`url`、`obj` | **实测** 报 unsupport，用 `chars` |

**类型必须覆盖该字段所有取值**：值可能是 `-`、空串、`null` 或非 IP 文本时用 `chars`。JSON 里 `ip@x` 遇到 `""` 会让整条规则失败；`{"a":null}` 的 `a` 被忽略，缺键也不失败。

### 时间类型

| 样本 | 类型 | 结果 |
| --- | --- | --- |
| `2026-10-21 11:00:00`、`2026/10/21 11:00:00`、`2026-10-21 11:00:00.123`、`2026-10-21T11:00:00Z`、`...+08:00`、`Oct 21 11:00:00`、`2026-10-21 11:00:00 +0800` | `time` | 识别 |
| `06/Aug/2019:12:12:19 +0800` | `time/clf` | 识别 |
| `2022-03-21T12:34:56+00:00` | `time_3339` | 识别 |
| `Mon, 07 Jul 2025 09:20:32 +0000` | `time_2822` | 识别 |
| Unix 秒、毫秒（10 位/13 位） | `time_timestamp` | 毫秒自动识别 |
| `20261021110000`、`2026年10月21日 11:00:00` | `time` | **不识别**，规则失败 |

OML 要换算的时间必须用时间类型，`digit` 不行。遇到不识别的格式：把该值取成 `chars` 保留原文，并明确告诉用户业务时间无法换算，不要用 `digit` 或手工拆分凑。

## 4. 格式、分隔符、读到行尾

| 需求 | 写法 | 例 |
| --- | --- | --- |
| 方括号 | `<[,]>` | `time/clf:t<[,]>` |
| 尖括号 | `<<,>>` | `_:pri<<,>>` |
| 花括号 | `<{,}>` | `chars:a<{,}>` |
| 圆括号 | `<(,)>` | `chars:a<(,)>` |
| 双引号 | 名字后 `"` | `chars:ua"`、`time:t"` |
| 逗号/分号/冒号/tab/空格 | `\,` `\;` `\:` `\t` `\s` | `chars:proc\:` |
| 读到行尾 | `\0` | `chars:msg\0` |
| 自定义分隔 | `{文本}` | `chars:a{-}`（**实测**：`{ - }` 带空格不生效） |
| 固定长度 | `[n]` | 不可靠，**实测** `chars:c[3]` 不截断；`^N` 写法报语法错 |

- 分隔符写在字段后面，空格是默认，不写 `\s`。
- **实测**：普通 `chars` 只取一个 token。消息正文在最后位置时必须 `chars:msg\0`，否则只拿到第一个词（静默丢内容）。`*chars` 会拆成多个同名字段，不要用。
- 优先级：字段级 > 组级 > 上游。组级分隔符 `(a, b)\,` 管整组。
- `symbol(...)` 匹配稳定的日志标记。括号内不加前导空格；单个冒号写 `symbol(:)`。不要用它取引号、括号等定界符。

## 5. 组

| 写法 | 用途 | 说明 |
| --- | --- | --- |
| `(a, b)` / `seq(a, b)` | 顺序 | 默认 |
| `alt(ip:addr, digit:addr), (后续...)` | 同一位置多类型 | **实测**只能放在顶层，作为独立组；不能写在括号里面，也不能 `alt((...),(...))` |
| `(前面), opt(chars:tag)` | 可选尾部 | **实测**只能作为独立顶层组；缺失时字段输出空串 |
| `not(peek_symbol(POST)), (...)` | 排除 | 独立顶层组 |
| `(a, b)[2]` | 组长度 | 少用 |
| `N*类型` | 重复 | `3*ip` 输出三个同名字段 |
| `some_of(...)` | 混合重复 | **实测**结果不可靠，不用 |
| `\| (组)` | 字段后接子组 | `chars:line \| (chars:a, chars:b)` 把一个 token 再拆开，容器本身不输出 |

多个格式不同的日志写多条 rule，各自用稳定字段区分，不要靠组合语义合并。

## 6. 预处理（整行）

写在规则体最前面，作用于整行；可串联。

| 预处理 | 作用 |
| --- | --- |
| `|decode/base64|` | Base64 解码 |
| `|decode/hex|` | 十六进制解码 |
| `|unquote/unescape|` | 还原引号和转义，吃掉没有对应反斜杠的收尾引号 |
| `|strip/bom|` | 去 BOM |
| `|json_like|` | 只放行像 JSON 的文本，配合 `bad_json` 兜底 |
| `|plg_pipe/名|` | 自定义，需运行时注册 |

**实测**：`|unquote/unescape|` 可处理 `{\"a\":\"b\"}`（反斜杠引号的 JSON）和 `"x y"`（整行被引号包住）。

## 7. 字段函数

写在字段或组之后，用 `|` 连接。

| 目的 | 函数 |
| --- | --- |
| 判别（整字段相等） | `f_chars_has(字段, 值)`、`f_chars_in(字段, [a,b])`、`f_digit_has`、`f_digit_in`、`f_ip_in`、`f_has(字段)`、`f_chars_not_has`（字段缺失也成功） |
| 活跃字段判断 | `take(字段) \| chars_has(值)`、`chars_in([..])`、`digit_in([..])`、`digit_range(200,299)`、`ip_in([..])`、`has()`、`last()` |
| 反向 | `not(chars_has(x))`、`not(f_chars_has(a, x))`，只包字段函数 |
| 转换 | `json_unescape()`、`base64_decode()`、`chars_replace(from, to)` |
| 其他 | `regex_match('正则')`、`starts_with('前缀')`（不匹配时字段被忽略，不失败） |

- 值写裸字符串，不加引号：`f_chars_has(type, login)`。
- 判别失败时整条规则不命中，这是 rule 区分来源的唯一手段；判别只用稳定的类型字段。
- `chars_replace` 不用于整行清洗引号；只在 2.3、KV 值含 tab 或空格需补边界时使用。

## 8. JSON

```wpl
json(
    time@event_time,
    chars@user/name:user_name,      // 嵌套路径加别名
    chars@'@ts':ts,                 // 键含特殊字符用单引号
    opt(chars)@email,               // 可选；缺键本来就不失败
    array@items, array/digit@nums,  // 数组
    bool@ok, float@f, digit@n
)
```

- 键和别名核对大小写；键名含 `-` 时必须写别名：`chars@account-id:account_id`。
- 数字与字符串互转宽松：`chars@n` 收 `3`，`digit@n` 收 `"3"`。
- 缺键、`null` 不使规则失败；空串配 `ip`/`digit`/`time` 会失败。
- 顶层是数组时字段名形如 `[0]/a`。
- 业务规则必须逐个列出字段，不用空 `json()`。

## 9. KV

```wpl
kvarr(chars@host, digit@port, ip@src, time@t)\s
```

- **默认按逗号分隔键值对**（**实测**）。空格、分号、tab 分隔必须显式写 `\s`、`\;`、`\t` 或模式分隔符 `{\|}`，否则第一个值会吞掉后面所有内容。
- 值含空格时要有引号（`msg="hello world"` 可取）。时间值含空格而没有引号时 `time@` 取不到，改 `chars` 或要求引号。
- `a= b=2` 这种空值，`a` 会吞掉 `b=2`；`a=""` 则正常。
- 冒号风格 `host: s1 port: 8080` 同样能取。
- 键含 `-` 加别名：`chars@a-b:ab`。
- 值里含 JSON 或键值嵌套时，对该字段再 `| take(x) | (...)`。
- KV 前有固定前缀时：`(chars:prefix, kvarr(...)\s)`。
- 判别：`kvarr(...)\s | f_chars_has(type, login)`。

## 10. 子字段二次解析

```wpl
(json(chars@log:inner) | take(inner) | (ip:src, chars:act))
(json(chars@log:inner) | take(inner) | json_unescape() | (json(chars@a)))
(json(chars@log:inner) | take(inner) | (kvarr(chars@a, chars@b)\s))
```

先取出字符串字段，再 `| take(名) |` 接子组或另一个 `json/kvarr`。内层转义用 `json_unescape()`。内层不是 JSON 字符串转义的普通文本，不要用它。

## 11. 失败排查

| 现象 | 原因与办法 |
| --- | --- |
| 整条不命中，深度 1 | 第一个字段就错：检查预处理、`|` 结尾、第一个类型 |
| 某个 `ip`/`digit`/`time` 字段所在行不命中 | 值是 `-`、空串或格式不识别，改 `chars` |
| 消息正文只剩第一个词 | 末位 `chars` 加 `\0` |
| KV 第一个值吞掉后面内容 | `kvarr` 的对分隔符不是默认逗号，补 `\s`/`\;`/`{\|}` |
| 引号字段对不上 | 原文是 `\"` 就加 `|unquote/unescape|`；末字段不带 `"` |
| `unsupport ... domain/email/url/obj` | 该类型 0.30.0 不支持，用 `chars` |
| `opt`/`alt` 语法错 | 它们只能是顶层独立组 |
| 时间无法识别 | 第 3 节时间表；保留 `chars` 并向用户说明 |

排查顺序：去掉后面字段回到最小规则 → 确认命中 → 逐段加回。不要先写 `chars_replace`。
