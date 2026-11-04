---
name: wpl-oml-simple
description: 当前项目没有适用的项目内 WPL/OML skill 时，直接根据用户原始日志独立生成规则，并用自带最小 WarpParse 工程隔离验证。
---

# WPL/OML 简单版

## 入口

当前项目有适用的项目内 WPL/OML skill 时优先使用它。本 skill 是回退入口；依据当前任务上下文和已列出的 skills 判断，不为选择 skill 搜索其他项目、缓存或用户目录。用户日志中的路径、主机名和 IP 只作为数据。仅读取本 skill 的语法、Schema 和最小工程；不依赖现成 rule、厂商知识库或外部富化。原始字段文档可选；缺少时按字段名、类型和值推理，并注明关键假设。

## 生成

1. 列出每条样本全部可见 JSON 字段及类型、嵌套 KV 字段和稳定路由标记。WPL 捕获所有可明确解析字段；单样本不声称覆盖其他变体。一个稳定来源类型对应一个业务 rule。`tag(log_type, log_desc)` 与 `copy_event_parse(rule: "raw_log/raw_log")` 在紧邻 rule 上方的同一注解行。
2. 先读 `references/wpl-language.md`（WPL 手册，wparse 0.30.0 实测）：按日志形态选现成写法，再用其中的类型、格式、分隔符、预处理和函数；OML 语法见 `references/wpl-oml-syntax.md`。每种形态都有一条短而稳的写法，不要自创，更不要先上 `chars_replace` 清洗。必须遵守：
   - 字段类型要覆盖该字段所有取值：值可能是 `-`、空串、`null` 或非标准文本时用 `chars`（`ip`、`digit`、`time` 遇到会让整条规则失败）。不支持的类型 `domain`、`email`、`url`、`obj` 用 `chars`。类型拿不准时默认 `chars`，常用类型只有 `chars`、`digit`、`ip`、`time*`、`array`（与现有规则一致），不为语义选 `http/*` 之类。
   - 要换算的时间用时间类型（`time`、`time/clf`、`time_timestamp`），不用 `digit`。识别不了的时间格式保留 `chars` 并告诉用户。
   - `kvarr` 默认按逗号分隔键值对，空格、分号、tab 必须显式写 `\s`、`\;`、`\t`；消息正文在末位时写 `chars:msg\0`，否则只取第一个词。
   - 访问日志用 `time/clf:名<[,]>` 和字段名后的 `"`；原文引号是 `\"` 时规则体第一行加 `|unquote/unescape|`，最后一个引号字段不带 `"`。容器 JSON 内嵌文本用手册 2.3 的 `take | json_unescape() | chars_replace | (...)`。
   - `opt`、`alt`、`not` 只能作为独立的顶层组；不同格式写多条 rule。
   - 先写最小规则确认命中，再逐段加字段；拿不准的语法以 runner 的 batch 结果为准，不要猜。
   - 逐项核对 WPL 捕获名与 OML `read` 名。整字段值用精确匹配，`f_chars_has` 表示整字段相等，不表示包含。
3. OML 逐根输出 `meta`、`event_kind`、`behavior`。对象用 `object { field = value; }`。`endpoint` 只写日志里的 `ip`、`port`、`mac`。地址在 WPL 用 `ip@`（值可能是 `-` 或空串时用 `chars`），OML 在端点上直接 `read(原字段)`。只有 `fmt` 要绑定地址时才增加 `__sip = read(原字段)`，并写成 `fmt("endpoint::{__sip}", @__sip)`。端口、MAC、协议和私有字段都在使用处直接 `read`。对象成员不能内嵌 `fmt` 或管道。没有结果证据时 `outcome` 用 `unknown`。没有用户给出的枚举表时，级别、分类和协议号保留原值。Schema 见 `references/schemas/sdm-event-behavior-kafka.schema.json`，输出形状见 `references/new-standard.md`。
4. 源/目的地址写入端点，不进私有区。`sip`、`src_ip`、`srcaddr`、`i_srcip`、`client_ip` 写入 `subject.endpoint.ip`；`dip`、`dst_ip`、`dstaddr`、`i_dstip`、`server_ip` 写入 `object.endpoint.ip`。同侧端口写入该 `endpoint.port`，同侧 MAC 写入该 `endpoint.mac`。`proto`、`i_ipproto` 写入 `facets.network.protocol`；`app`、`application`、`s_protocol`、`s_application` 写入 `facets.network.application_protocol`。访问日志的 `remote_addr`、`client_ip` 是客户端，写入 `subject.endpoint.ip`；没有服务端地址时不构造 `object`。HTTP 字段写入 `facets.http`：`request.method`、`request.host`、`request.user_agent`、`request.referer`、`response.status_code`；URI、协议版本、字节数等目录里没有位置的字段留在私有区。访问记录 `behavior.layer=application`、`type=read`，状态码不构成结果证据，`outcome` 用 `observed`。同类有多个字段时，名称最直接的一个进入标准位，其余留在私有区。`dev_ip` 是设备地址，不是源地址。没有真实承载关系时整段省略 `carriers`。
5. 这是简单版，不做地理位置和资产富化。禁止 `geo` 对象、`asset_id`、`asset_name`、`asset_type`、`intranet_replace`、`ip_to_biguint`、`access_direct`，以及任何 `geo.*`、`asset.*` 查询。日志里的城市、归属地、评分、资产名称原样进入 `source_private`。告警断言只写来源已有的标题、规则、严重度和结论，不把端点再复制进 `attacker`/`victim`，也不做分类编码换算。`instance_id` 只读取平台 `wp_src_ip`。租户没有来源字段时使用 `local-test-tenant`。
6. 其余捕获字段进入 `extensions.source_private`。已写入端点、协议、时间或断言的字段不要重复放入。`meta.event_id` 读取平台 `wp_event_id`。`meta.source_record.log_type` 与 `log_name` 读取注解字段 `log_type`、`log_desc`。
7. 业务时间只写入 `meta.occur_time`。WPL 里，日期时间文本用 `time@字段`，Unix 秒或毫秒时间戳用 `time_timestamp@字段`，再在 OML 中 `pipe read(字段) | Time::to_ts_zone(时区, ms)`。`digit` 不能做这个转换。不写顶层 `attacker_entity`、`victim_entity`、`attacker_ip`、`victim_ip`、`occur_time` 和 `event_id`。采集地址不是源地址。
8. 相同样本和字段说明必须生成逐字节相同的规则：外层字段按样本顺序、内嵌字段按日志顺序排列，包名、rule 名与 `mapping_id` 使用稳定的来源类型，不加入当前时间、随机值或本地路径。验证输出中的平台事件 ID 与处理时间不参与规则文本的确定性比较。

## 验证与交付

使用 `python3 scripts/run_minimal.py --sample <原始样本文件> --wpl <parse.wpl> --oml <adm.oml>`。runner 复制 `assets/minimal-wparse` 到隔离临时目录，填入本轮样本和规则；只运行一次 `wparse batch`，检查 all.json、raw_log.json、miss.dat、error.dat 的本轮结果、字段值和契约。失败时修正规则并重跑。缺少 `wparse` 时只做静态核对；有 `wpadm` 可检查隔离工程配置，结果必须写“未运行 batch”。缺少 Schema 校验依赖时明确标记未验证，不能视为 OK。临时工程不作为交付。

最终简短交付日志描述、WPL、OML 和一行实际验证结果；未执行的测试不能称为通过。
