---
name: wpl-oml-standard
description: 用户贴一条或多条原始日志，直接写出 WPL 和 SDM2 标准 OML（含地理位置、资产富化），写入 ~/wpl-oml/<package>/ 并用 wpl-check 验证；不要先读取项目规范、样本或扫描目录。用户点名了目标工程和 package 时，才按其 org-desc.md 与 package 级 batch 门禁审计；用户说「全量」时按厂商补样本并统计命中。
---

## 多个 skill 并存时

本仓库按分支提供四种互不相同的 skill，正常情况下一个环境只安装其中一个：

- `wpl-oml-standard`：一次完成 WPL 解析与 SDM2 标准 OML，含地理位置、资产富化（本 skill）
- `wpl-oml-ingest`：只做采集端：来源 WPL、平铺 OML、业务与原文双路、传输给富化端
- `wpl-oml-enrich`：只做富化端：接收平铺 JSON，做 log_type 路由与 SDM2 标准 OML 富化
- `wpl-oml-simple`：面向客户：简单 WPL 解析加简单 OML 映射，不含地理位置与资产富化

如果当前环境同时装了多个 `wpl-oml-*`，而用户没有点名使用哪一个，先问用户“这次用哪个 skill 生成规则”，得到答复后再继续；不要自行猜测。用户已经点名时直接使用被点名的 skill。

## 硬性边界：只依赖本 skill 的资料，禁止扫描

分析和写规则只依据：用户粘贴的原始日志、用户**点名给出的单个文件路径**、本 skill 目录里的 `SKILL.md`、`references/`、`scripts/`。没有点名路径时，连当前工作区也不盘点。

**禁止的操作：**
- 列出或搜索家目录、工作区根、`/Users`、`$HOME`、`~`、当前用户名目录、`Documents`、`Downloads`、`Library`、`Projects`：包括 `pwd`、`ls`、`ls -R`、`rg`、`find`、`grep`、`fd`、List/Explore/Glob。这会扫到微信等私人文件。
- 把「读 SKILL.md」和任何 `pwd`/`ls`/`rg`/`find` 写在同一条命令里。
- 按文件名搜 `AGENTS.md`、`org-desc.md`、`*wpl*`、`*oml*`、`*manifest*`、厂商名。
- `rg --files` 列出 skill 目录或工作区。
- 探测 CLI：`command -v`、`which`、任何 `--help`。
- 没有目标工程时跑 `wpadm check`、`wparse batch`、`check_pipeline.py`。
- 未经用户要求写 `work-log.md`。

读完本 SKILL 后**直接写规则**，不要先探索工作区。第一条有效动作：创建 `~/wpl-oml/<package>/` 并写入 `sample.dat`、`parse.wpl`、`adm.oml`。

**若已经误扫：** 丢掉搜索结果，不要打开命中文件，不要为此向用户道歉并结束任务。立刻按最短路径写三个文件并验证。违规的补救是继续完成，不是停止。

唯一例外：用户明确说「全量」，才按本 skill 的「全量」一节处理**用户指定仓库**里的 package。

## 最短路径（没有目标工程时，目标 2 分钟内完成）

思考只做三步，不要探索：看样本形态 → 套本文件里的写法 → 写文件并验证。不要复述资料，不要列目录，不要写工作记录。

1. 从样本选一种形态（见下表），直接写 WPL/OML，package/rule 用短来源名。
2. 只允许再读这些文件（最多 2 个，按需）：`references/form-recipes.md`；OML 默认 `references/templates/oml-skeleton.oml`（SDM2）。用户点名了 `log_record` / 指标 时才换对应骨架。其他 `references/` 默认不读。
3. 写入 `~/wpl-oml/<package>/` 三个文件。验证只跑两条，分开跑，不要用 `&&`：
   - `wpl-check` **不认** `#[tag]` / `#[copy_event_parse]`。检查时用去掉注解的副本（或临时去掉再写回）。最终交付的 `parse.wpl` 仍保留注解。
   - `wpl-check syntax <去注解的wpl>`
   - `wpl-check sample --print <去注解的wpl> sample.dat`
4. 失败只改一处，最多重试 3 次；第一次失败先对照 `references/form-recipes.md` 末尾「自定义分隔符、过滤边界、注解与格式」，不要自己猜转义。通过后在回复里打印数据类型、目录、完整 WPL、完整 OML、两条验证结果。
   - **格式**：WPL、OML 必须多行缩进，每个字段一行，4 空格缩进，禁止压成一行。回复里的代码块与文件一致。
   - 3 次仍失败：交付当前文件并写明卡在哪一行、哪条报错；不要声称通过。
5. 工具调用预算：写文件 + 两次检查 + 至多 3 次修正。超过就停，交付当前最好结果并说明卡在哪。

### 形态速查（细节见 `references/form-recipes.md`）

| 样本特征 | 形态 | WPL |
|---|---|---|
| `{` 开头 | 纯 JSON | `( json(...) \| f_chars_has(键, 值) )` |
| `k=v,k=v` | 逗号 KV | `( kvarr(...) )` |
| `k="v" k="v"` | 空格/引号 KV | `( kvarr(...)\s )` |
| `<n>` + RFC3339 + `k=v,` | Syslog + 逗号 KV | `_:pri<<,>>, time_3339, host, pid, kvarr(...)` |
| `<n>` + 模块 + 空格 KV | Syslog + 空格 KV | `_:pri<<,>>, chars:info\:, kvarr(...)\s` |
| `<n>` + `k=v\|k=v` | Syslog + 竖线 KV | `kvarr(...){\|(\S=)}` |
| `<n>` + 头 + `{` | Syslog + JSON | `_:pri<<,>>, N*_, symbol(标记), json(...)` |
| `<n>` + 类型词 + `[{` | Syslog + 类型 + JSON 数组 | `symbol(类型), (chars\[), json(...)` |
| 外层 JSON 含 `log` 字符串 | 容器包原文 | `json(...) \| take(log) \| json_unescape() \| (内层)` |
| `ip - - [时间] "GET` | 访问日志 | `ip:sip, 2*_, time:timestamp<[,]>, chars:request", ...` |
| 文本里是 `\"` | 转义引号 | 规则体第一行 `\|unquote/unescape\|` |
| `<n>时间\|!类型\|!IP\|!{` | 自定义分隔符 | `time:t{\|!}, chars:log_type{\|!}, ip:d{\|!}, json(...)` |

- `#[tag(..., copy_event_parse(rule: "raw_log/raw_log"))]` 写在 **rule 上一行、package 内**。
- 判别管道贴在 `json(...)` 或 `kvarr(...)` 后面，不要贴在整个 `(...)` 组后面。
- 被遮盖或含 `xxx` 的地址用 `chars` / `array/chars`，不要用 `ip`，也不做 GeoIP。
- 列表地址用 `array/chars`，不要用 `array`（会变成 `array/float`）。

### 行为速查（不要再读行为长文）

| 样本 | category | layer / type / operation | outcome |
|---|---|---|---|
| 登录且 Success/成功 | auth | application / read / logon | allowed |
| 登录失败、拒绝 | auth | application / read / logon | denied |
| WAF/IDS 拦截、拒绝 | alert | application / read / detect | denied |
| 访问日志、放行流量 | network | application / read 或 flow | observed |

看不出结果用 `unknown`。认证成功走 `allowed`，不要用 `success`。

## CLI 能力（已确认，禁止再探测）

本机默认已有：`wpl-check`、`wparse`、`wpadm`，路径一般是 `/usr/local/bin/`。

| 场景 | 命令 | 不要做 |
|---|---|---|
| 无目标工程 | 只跑上面两条 `wpl-check` | 不要 `help`、不要 `wpadm`、不要 `wparse batch`、不要 `check_pipeline.py` |
| 有目标工程 | 再跑本 skill 的 `check_pipeline.py --package ... --run-batch` | 不要先 `wpadm --help` |
| `wpl-check` 报 invalid keyword 且指向 `#` | 去掉注解再查，不是规则写错 | 不要改 `--rule` / `--auto` 反复试 |
| 独立目录 `wpadm check` 报 load engine config failed | 预期失败，忽略 | 不要为此 `wproj init` |

## 文档分层（默认不读长文）

| 何时 | 读什么 |
|---|---|
| 每次 | 本 `SKILL.md` 的最短路径、形态速查、行为速查、CLI、输出域分流 |
| 形态拿不准 | 只加 `references/form-recipes.md` |
| 无工程写 OML（默认 SDM2） | 只加 `references/templates/oml-skeleton.oml` |
| 用户点名 `log_record` / 运行日志 | `references/runtime-log-standard-catalog.md` + `templates/oml-log-record-skeleton.oml` |
| 用户点名指标 / metrics | `references/metrics-standard-catalog.md` + `templates/oml-metrics-skeleton.oml` |
| 用户点名了目标工程 | 才读该 package 的 `parse.wpl` / `adm.oml` / `org-desc.md`，以及本 skill 的 Schema、`check_pipeline.py` |
| 不要主动读 | `wpl-language.md`、`new-standard.md`、`workflow.md`、`behavior-judgement.md`、`sdm2-log-standard-catalog.md`、`source-guides/**`、contracts、字段归档 |

长文档保留给点名工程后的审计，不参与「只给一条日志」的默认路径。

## 没有目标工程时：自己分析和编写，不要询问

用户给了原始日志或样本，但没有提供目标工程、package 或 `org-desc.md` 时，**直接建模，禁止输出 `NEEDS_INPUT`，禁止向用户索要路径或文档。**

- 只依据这条样本和本 skill 自带资料（`references/`、骨架、Schema、行为字典）完成 WPL 和 SDM2 标准 OML。
- 从样本推断来源、日志类型、字段和业务语义：产品名、规则名、动作、结果（如 WAF 拒绝、SQL 注入）都算有效证据，按 skill 口径映射到 `behavior`、`outcome`、`data_source.category`、`record_kind`。
- package 与 rule 用短而明确的来源简称（如 `safeline`、`nginx`），单规则时二者同名。
- 文件写到 `~/wpl-oml/<package>/`：`sample.dat`（原文）、`parse.wpl`、`adm.oml`。不要去工作区里找或改其他规则工程。
- 验证只跑「最短路径」里的两条 `wpl-check`。没有目标工程时不要跑 `wpadm`、`wparse batch`、`check_pipeline.py`，也不要扫描 `models/`。
- 最终回复打印数据类型、测试目录、完整 WPL、完整 OML 和验证结果。不要另写工作记录。
- 只有样本本身被截断、明显不完整，无法判断格式时，才说明缺哪一段原文；工程路径和 `org-desc.md` 永远不是停下来的理由。

用户**主动提供**了目标工程和 package 时，才进入该仓库的 `models/wpl`、`models/oml`、`org-desc.md` 和 package 级 batch 门禁。

# WPL/OML 规则技能

本技能默认使用 SDM 行为事件物理载荷标准：必选 `meta`、`event_kind=behavior`、`behavior` 和五个顶层兼容字段，可选 `subject/object`、`carriers`、`facets`、`observation`、`extensions`。用户点名 `log_record` / 指标 时改走对应输出域。旧平面字段（`roles_obj`、`facets_obj`、`source_finding_obj`、`extensions_obj`）、旧投影和旧 `interim-doris-v1` 校验不再作为生成或验证依据。

**口径优先级**：`references/schemas/sdm-event-behavior-kafka.schema.json` 与 `scripts/check_pipeline.py` 是可执行的最终口径；本文件与 `references/*.md` 必须与之一致。发现文档与 Schema/脚本冲突时，以 Schema/脚本为准并同步修正文档，不得按个人理解另立写法。仓库 `readme.md` 中的 `event_category`、`source_finding`、分类三字段等旧口径不再适用。

## 入口与资料

先判断用户有没有给出目标工程和 package：

- **没有**：走「没有目标工程时」，只读本 skill 资料和这条样本，自己分析和编写，不要盘点工作区，不要输出 `NEEDS_INPUT`。
- **有**：再盘点该工程内的目标 package：
  1. `models/wpl/<package>/parse.wpl` 和 `models/oml/<package>/**/adm.oml`；
  2. `data/in_dat/<package>/gen.dat`（每行一条正向原始日志）；
  3. 对应 `org-desc.md`（有则作为来源字段和枚举依据，没有则按样本推断，不要停下来问）；
  4. `topology/sources/wpsrc.toml` 当前启用的 file source；
  5. 本 skill 的新标准资料：`references/new-standard.md`、`references/migration-sdm-event-behavior.md`、`references/workflow.md`、`references/wpl-oml-syntax.md`、`references/field-redaction.md`、`references/schemas/sdm-event-behavior-kafka.schema.json` 和 `references/contracts/` 中的行为字典、行为表 DDL/Routine Load。`references/source-guides/` 只在用户指定了该厂商、且本 skill 自带对应归档时才读，不要去用户仓库里搜。

样本被截断、无法判断格式时才输出 `NEEDS_INPUT` 并说明缺哪一段原文。行为、结果、实体类型优先用样本里的动作、状态、产品名和规则名推断；`org-desc.md` 不是必需项。具体实体属性缺失不必阻断：能从样本或文档确定语义时直接固定 `entity_type`，再按实际字段补充详情和富化。

## 输出域分流

写规则时以用户点名的规范为准。没点名就默认 SDM2，不要根据样本形态自行改走 `log_record` / 指标，也不要为此询问用户。三套规范互不混写。`app_log` / `infra_log` 已合并回 `log_record`，点到旧名也按 `log_record` 写。

用户说法识别（点名了才换域）：

| 用户点名 | 输出域 | 规范与骨架 |
|---|---|---|
| 未点名；或 `sdm2` / SDM2 / 行为 / 安全行为 | `sdm2_log.sdm_event_behavior`（+ `raw_log` 1:1） | `references/sdm2-log-standard-catalog.md`、`templates/oml-skeleton.oml` |
| `log_record` / 运行日志 / `app_log` / `infra_log` / 应用日志 / 组件日志 | `runtime_log.log_record`（v2.0） | `references/runtime-log-standard-catalog.md`、`templates/oml-log-record-skeleton.oml` |
| 指标 / metrics / `agent_uplink_metrics_frame` | VictoriaMetrics 导入形状 | `references/metrics-standard-catalog.md`、`templates/oml-metrics-skeleton.oml`；`name`/`rule` 固定 `agent_uplink_metrics_frame` / `agent_uplink/agent_uplink_metrics_frame` |

运行日志与指标帧不要写 `meta`/`event_kind`/`behavior`，不要做 GeoIP/资产。高危 DDL / 鉴权失败仅在用户点名双出或同时点名 `log_record` 与 SDM2 时一源双出，同一 `raw_id`。

## 场景路由

- **文档建模**：有 `org-desc.md` 就和样本一起读；没有就只按样本和本 skill 资料生成 WPL，再按用户点名的输出域生成 OML（未点名默认 SDM2）。不要因为缺文档而停下。
- **WPL 字段类型**：先读 `references/wpl-language.md`。类型拿不准时默认 `chars`，常用只有 `chars`、`digit`、`ip`、`time*`、`array`（与 `models/wpl` 现有规则一致）；不用 `email`、`url`、`domain`（不支持），不为语义选 `http/*`；值可能是 `-` 或空时不用 `digit`/`ip`/`time`。
- **已有规则审计**：先解析样本取得实际命中 rule、字段名、值和运行时类型，再检查 OML 是否消费、投影和富化是否完整。
- **OML 缺失/不合规**：先修正 WPL 的字段捕获和路由，再重建 OML；不在 OML 中猜读不存在的字段。
- **规范变更复核**：全仓搜索旧字段、旧枚举和旧 outcome 赋值，删除旧路径后只跑一次 package 门禁。
- **全量**：用户说「全量」时只做下面这一节，不改 WPL/OML。
- **新增字段脱敏**：每新增来源字段或 OML 输出字段，先按「新增字段脱敏」节和 `references/field-redaction.md` 判断，再写入规则。不要凭字段名批量脱敏，也不要改历史字段。

## 全量

用户说「全量」时，对 `models/wpl/` 里除 `raw_log` 以外的每个 package 做一次完整校验，并把结果写到仓库根目录 `batch-hit-stats.md`。一次加载全部 WPL 和 OML，再按厂商单独跑 `wparse batch -p`。不要用 `--wpl` 只加载一个 package，否则 V1/V2/V3、ignore 和跨包抢匹配都会算错。

1. **样本**。使用 `data/in_dat/<package>/gen.dat`。文件不存在或为 0 字节时，把 `models/wpl/<package>/sample.dat` 写入该路径，并保证文件以换行结尾。已有内容的样本不覆盖。`sample.dat` 也没有时，在文档里把该厂商标为不一致并写明缺少样本，不跳过其他厂商。
2. **Source**。只改 `topology/sources/wpsrc.toml` 里 `enable = true` 且 `connect = "file_src"` 的 `[sources.params] file`。每个厂商跑之前设为 `"<package>/gen.dat"`。全部跑完后，无论成败，都恢复为 `"gen.dat"`。不要改前面已禁用的同名 source。
3. **计数**。输入是 `gen.dat` 的非空行数。命中只统计日志 `wpl parse suc! wpl:<path>` 中以当前 `<package>/` 开头的 path，排除 `raw_log/`。同一 OML 上的 V1/V2/V3 和 `ignore`、`ignore_v2`、`ignore_other` 各自单独计数。path 的 package 不是当前厂商时，记为跨包接走，不计入本厂商命中。同时记录 `default`、`miss`、`error` sink 的条数。
4. **名称**。规则列去掉厂商前缀，保留包内路径，例如 `cs_attack_alert_log/anti_bfa`。OML name 来自 `adm.oml` 头部的 `name`，并用 `rule` 及其续行、`ignore*` 通配做对应。业务 name 不带厂商前缀。`ignore` 的 name 保留 `<package>/ignore`。命中了规则但没有 OML 时，name 写 `—`。
5. **文档**。覆盖根目录 `batch-hit-stats.md`。开头固定一节「输入与命中不一致」：有差异就列表，没有就写「无」。列是厂商、输入条数、命中条数、差额、说明。说明要写明跨包接走的规则、进入 default 的规则，或缺少样本。总表和该厂商分节里，不一致的厂商名用粗体。其后是全厂商总表（厂商、输入条数、命中条数），再按厂商写 `## <package>`，表列是厂商、规则、OML name、条数。条数降序，条数相同按规则名排序。
6. **校验**。文档写完后核对一遍：每个厂商的输入、本厂商命中、default/miss/error 都有结论；每条本厂商命中都能对应到 OML name，对不上的 `—` 已出现在开头不一致表；跨包接走已出现在开头不一致表；`file` 已恢复为 `"gen.dat"`。全量只输出这份文档，不修改规则。

## 新增字段脱敏

新增来源字段或 OML 输出字段时，按 `references/field-redaction.md` 执行。该口径只约束未来新增字段，不回溯已处理字段。算子能力见仓库根目录《WarpParse-0.30.0-数据脱敏分析.md》。缺少字段定义时按样本里的实际取值判断，不要停下来问；也不要凭 `name`、`id`、`host` 等字样把产品名、用户名、域名或设备地址当成自然人信息。样本本身缺失时才标记 `NEEDS_INPUT`。

按这个顺序判断：含义、全部输出位置、用途、读者、方法、副本与下游。方法只在 `remove`、`mask`、`hash`、`tokenize` 和保持原值中选择，并写明理由。

- 可直接认证的密码、私钥、签名 secret、可用 API 凭据、一次性验证码、会话凭证：标准化输出默认 `remove`。确有授权恢复需求时再评估 `tokenize()`。不要把凭据原值做成无盐哈希后继续公开。
- 独立手机号、邮箱、证件号：不需要精确原值时按真实类型 `mask`；只需等值统计时另生成 `hash()`。需要联系、检索或取证时先做分层输出，不在同一个可见 JSON 里同时放原文和遮盖值。
- 网络地址、域名、URL、账号和实体 ID：检测或关联需要精确值时保持原值。`mask(ip)` 会改变地址，使用同一原值生成的 `ref_id` 必须一起设计。
- 混合文本里的敏感片段先由 WPL 拆成具体字段再定点处理。不能拆开时标出证据访问边界，不整段删除命令、请求或原始日志。
- `hash()`、IP 映射依赖 `sec_pii_salt`，`tokenize()` 依赖 `sec_pii_key`。密钥只放 WarpParse 的 `.warp_parse/sec_key.toml`，不写入规则仓库、日志或 Station 页面。

交付时说明字段含义、所选方法、下游是否依赖原值、样本覆盖和验证结果。验证用真实样本的有值和空值（数组再加单值、多值），跑 `wpadm check --what oml --only-fail` 和目标 package 的 `wparse batch`。报告只写敏感值是否存在、是否变化、遮盖格式，不写真实密码、密钥或令牌。临时输入、输出和测试密钥用完即删，不覆盖仓库里已有的追加输出。

## I–N 证据链（不可跳过）

流程图中的 `I–N` 是生成 OML 前的事实来源：

1. **I/J：规则存在性与路由**：确认目标 WPL rule 与 `log_type` 唯一对应；不能用通配符或猜测规则代替。
2. **K：解析调用**：本地 `127.0.0.1` debug parse 的 `logs` 参数只接受单条原始日志；必须按 `gen.dat` 非空行逐条调用（可使用脚本内有界并发），不能把 NDJSON/多行样本拼成一次请求。本地不可用且用户允许时才调用远程服务；均不可用则标记 `NOT_RUN`。
3. **L/M：命中证据**：保存命中 rule、全部捕获字段、样本值和运行时类型；解析服务不可用时不得声称字段完整。
4. **N：OML 覆盖审计**：以单个 WPL rule 及其精确对应的 OML 为边界，逐项比对捕获字段与标准消费/私有保留，报告遗漏、重复消费、类型不符和无证据赋值；禁止用 package 字段并集相互抵消缺口。

没有这条证据链，就不能判断 OML 是否漏字段，也不能开始富化或生成最终模型。

## 新 OML 口径

- 先定义唯一 `__` 临时归一化值，再让 `meta`、对象和 observation 复用；同一来源字段不得反复推导。纯转手不建变量：`__x = read(x)`（变量名与字段名相同）必须删掉定义行，消费处直接 `read(x)`；`__a = read(__b)` 这种只转手一次的也必须内联为 `read(__b)`。`__` 只留给真实变换——`pipe` 转换、`fmt` 拼接、`match` 枚举归一、`select` 查询结果、类型标注（如 `__host_ip: ip`）和需复用的同一次取时。
- `__` 不是隐藏旧字段的手段：每个临时值必须至少被一个后续标准对象、富化查询、方向计算或辅助投影真实消费；重复定义应删除，只有读取但没有消费者必须 `FAIL`。
- `meta.mapping_id` 直接写 `chars(<package>.<log_type>.behavior.v2)`，版本固定 `v2`。禁止 `__mapping_id`。`meta.data_source.product` 与 `vendor` 一样直接 `chars(...)`，禁止 `__product = chars(...); product = read(__product);`。
- `meta.source_record.log_type` 固定 `log_type = read(log_type);`，值是 WPL rule tag 注入的 `log_type`。源日志自己的类型键保持原名，不要捕获成 `log_type`。
- `meta.source_record.log_id` 优先用源日志的记录标识。字段名按厂商文档和样本确定，不限定叫 `log_id`。能确定时写 `read(option:[该字段, wp_event_id])`，源字段缺失时回退 `wp_event_id`。文档和样本都看不出记录标识，或源日志没有这个字段时，写 `read(wp_event_id)`；修改已有规则时不要猜测，保持原赋值。
- 业务 JSON 规则必须逐字段平铺，禁止 `json()` 空参数整包接收。`ignore` 规则允许 `json()`。
- 顶层保留五个兼容投影字段 `attacker_entity`、`victim_entity`、`attacker_ip`、`victim_ip`、`occur_time`；顶层 `event_id` 禁止输出。事件标识仍写入 `meta.event_id`，业务时间同时写入 `meta.occur_time` 和兼容字段 `occur_time`；攻击者和受害者实体写入标准对象及 `observation.assertion.attacker[]`、`observation.assertion.victim[]`。
- 上述四个顶层兼容字段必须逐条输出，缺值时为 `chars("")`。对每个 WPL rule 先核对实际捕获字段，再追溯 OML 中 `__sip`、`__dip`、`__attacker_ip`、`__victim_ip` 等标准投影变量读取的**原始字段**；不能假定所有日志都叫 `src_ip`、`dest_ip`，也不能用这些带 `ip` 类型的临时变量给顶层兼容字段赋值。按本条日志实际存在的来源字段依次取值：`attacker_entity` 为攻击者 IP → 攻击者 host → 源 IP → 源 host → 空字符串；`victim_entity` 为受害者 IP → 受害者 host → 目的 IP → 目的 host → 空字符串；`attacker_ip` 为攻击者 IP → 源 IP → 空字符串；`victim_ip` 为受害者 IP → 目的 IP → 空字符串。每级用 `match read(原始字段) { is_empty() => 下一级或 chars(""); _ => read(原始字段); }` 处理空值，不依赖 `read(option:[...])` 判断空字符串。该兼容赋值与下文四类 IP 到标准对象、断言和富化的投影相互独立。
- 三个时间字段分工固定，不得混用：`occur_time` 取日志自身发生时间（`log_time`、`observed_at`、`create_time` 等）并转为 Unix 毫秒；`ingest_time` 取采集端入库时间，写 `read(now)`（A 侧 `Now::time()` 的输出）；`parse_time` 才是本端处理时间，写 `pipe Now::time() | Time::to_ts_ms`。`occur_time` 与 `ingest_time` 不得同读一个字段。
- `behavior.outcome` 由样本或文档里的结果/动作证据推导（如拒绝、阻断、拦截 → `denied`，放行、成功 → `allowed`）。来源 action 保留原值，不能直接复制成外层 outcome；样本和文档都看不出结果时用 `unknown`，不要为此询问用户。
- `event_kind` 当前唯一值为 `behavior`；`observation` 是行为事件的附属判断，不独立成事件，`state` 暂不启用。`behavior.layer` 按实际观测层次取 `network/system/application`，`behavior.type` 按官网五类闭集取 `appear/read/change/disappear/flow`，`behavior.operation` 是归属该五类的具体开放动作，`behavior.message` 只描述事实。`read` 表示原地访问，`flow` 表示跨边界或改变位置；结果按处置段 `allowed/denied`、执行段 `success/failed`、记录段 `observed/unknown` 三段语义选择，不能混用。
- `category_code`、`category`、`confidence`、`default_alert_name` 是旧 `source_finding` 分类映射字段，不是 SDM2 行为或实体字段，因此新规范未明确要求时不查询或输出它们。但不能因此丢弃建模证据：先读厂商 `org-desc.md` 的字段枚举；若没有枚举，再按精确 `log_type` 查询 `models/knowledge/alert_cat_level/data.csv`，核对 `origin_alert_cat_*`、一/二级分类名称/编码和 `category_code/category`，并结合样本值参与计算 `behavior.layer/type/operation` 及有明确依据的 `outcome`。分类值只能约束候选行为语义，不能在缺少具体动作/结果证据时单独决定五类行为或 outcome。`entity_type` 可由日志类型标题、业务说明或明确枚举直接固定；具体 IP/host/process/file 字段用于补充实体详情和富化，不是确定类型的唯一前提。源 `virus_type/attack_type/rule_category` 等字段只有在与日志业务说明/枚举联合后明确指向实体种类时才可采用，否则再按文件路径/哈希、终端地址、进程名称/路径等实体证据确定 `file/endpoint/process`。`default_alert_name` 只能作为内部标题回退，不输出为断言字段。
- `references/contracts/event_operation_dictionary.json` 的版本字段只表示字典自身版本，不是事件 `meta.schema_version`；事件信封固定使用字符串 `"2.0"`。
- `data_source.category` 官网闭集为 `auth`、`network`、`audit`、`system`、`alert`、`other`，但本仓生成只允许前五个；`other` 禁止写入（门禁 `FAIL`）。WAF、IDS、告警类按 `alert`，访问/流量按 `network` 或 `audit`，认证按 `auth`，主机按 `system`。文档和样本都无法归入前五个时用 `alert`（检测类）或 `audit`（记录类），不要为此询问用户。
- UDP/TCP 接入层提供的上报设备地址统一命名为 `device_ip`，OML 先归一化为 `__device_ip`，再写入 `meta.data_source.instance_id`；值必须是纯 IP，不加 `collector` 前缀。它表示传输来源，不得写入 `subject/object`、`attacker_ip`、`victim_ip` 或 `observation.observer`。原始日志中的 `dev_ip` 只有在文档确认其同为上报设备地址时才能复用；不能用 `sip`/`dip` 代替。
- `subject/object` 是实体角色，未知时**整个键不写**（OML 没有 `null` 字面量，`x = null;` 会编译失败）。禁止 `is_empty() => read(null)`，也禁止再套一层 `match` 去读它；`read(null)` 不是字段，读不到内容。可选对象直接 `read` 已经算好的值。禁止空对象；`ref_id` 必须稳定、非空、带实体类型前缀，允许来源路径、GUID 或哈希，不强制 OML 计算 SHA-256。
- `carriers` 只在有真实承载关系时输出，每项必须带与 `entity_type` 同名的详情对象；没有载体时**整个键不写**。引擎不输出空数组，`carriers = array {};` 无效且门禁 `FAIL`。
- 禁止用 `event_id`、`wp_event_id`、`log_id` 或批内序号充当实体 `ref_id`。官方规定身份未采集时角色留空、不造占位：来源值缺失或为 `-`/`----`/`0` 等占位值时，整个 `subject/object/carrier` 角色省略；`endpoint::0`、`process::----` 这类 `ref_id` 门禁 `FAIL`。
  - `observation.assertion` 表示来源侧检测/告警结论；普通流量、访问、审计事件不得仅因存在 severity 或规则字段而制造告警断言。
- 官网当前机器目录已登记 `facets.network.direction`、`facets.network.source_zone`、`facets.network.target_zone`、`facets.network.session_id` 和 `facets.network.nat.original/translated.*`；`facets.network.session.start_time/end_time/duration_seconds`、`facets.network.traffic.request_*/response_*` 尚未登记，不能直接作为标准输出。认证会话可使用已登记的 `facets.authentication.session.start_time/end_time`、`auth_result`、`auth_failure_reason` 和 `session_id`；不要把认证会话字段跨到网络会话。攻击方向使用已登记的 `observation.assertion.attack_direction`，不能写回 `facets.network.direction`。
- 四类 IP 使用固定投影，不再按日志类型或其他 file/process/resource 实体临时裁决：
  - 只有 `attacker_ip/victim_ip` 时：attacker 固定写入 `subject.endpoint` 和告警的 `observation.assertion.attacker[].endpoint`；victim 固定写入 `object.endpoint` 和告警的 `observation.assertion.victim[].endpoint`。两处相同角色必须复用同一 IP、GeoIP、资产和 `ref_id`。
  - 同时存在 `sip/dip/attacker_ip/victim_ip` 时：`subject.endpoint` 固定承载 sip，`object.endpoint` 固定承载 dip；告警的 assertion attacker/victim 分别固定承载 attacker_ip/victim_ip。各自 GeoIP 与资产必须跟随对应 IP，禁止交叉复用。
  - 只有 `sip/dip` 时：sip 写入 `subject.endpoint`，dip 写入 `object.endpoint`；没有来源攻击判断时不制造 assertion attacker/victim。
  - `carriers` 禁止承载 sip、dip、attacker_ip、victim_ip 及其 GeoIP/资产；它只表达父进程、脚本引擎等真实承载关系。file/process/resource 也不得抢占上述已确定的四类 IP 主客体位置，需要保留时使用标准 facet、assertion 证据字段或有明确关系的 carrier。
- 只对文档明确的通信或攻防 IP 查询 GeoIP，并写入上述固定角色对应的 `endpoint.geo`。`geo`、`system`、`organization` 直接写在承载该 IP 的 `endpoint`/`host` 对象里面，成员用 `read` 查询结果；不要抽成 `__obj_*`/`__opt_*`，不要对这三个对象使用 `skip_empty`。GeoIP 可输出 `continent_name`、`country_code`、`country`、`province`、`city`、`latitude`、`longitude`，无值时不伪造字段。官网当前没有 `endpoint.resource`，资产归属需要平铺到 `endpoint.asset_id`、`endpoint.asset_name`、`endpoint.asset_type`、`endpoint.system.{id,name}` 和 `endpoint.organization.{id,name}`；`asset_id` 不参与 endpoint `ref_id`，且应与同一资产在 host/device 上的编号一致；`asset_name` 不等同于 `host.name`；`asset_type` 是资产系统来源归一值，判定出实体后才按需归一到 `device.type` 或 `resource.kind`；`system_id/system_name` 对应 system，明确的组织/部门 ID/name 对应 organization。相关终端资产快照才评估 `extensions.profiles.endpoint_asset`。查询输出变量未被最终对象消费直接 `FAIL`。
- 所有 **GeoIP** 的 `ip_to_biguint` 管线必须先执行 `intranet_replace("202.106.0.0")`：它按 `[intranet_nets]` 配置（内置 RFC1918/loopback/ULA，可追加企业网段）判断内网，内网 IP 替换为固定 IP，避免错误富化为外网地理位置。原始 IP 仍用于事件对象和方向计算；任何一处缺失门禁 `FAIL`。**资产查询**（目标变量名含 `asset`）需要真实地址匹配，禁止使用 `intranet_replace`，写了同样 `FAIL`。`ignore*` 规则与 `raw_log` 不是行为事件，豁免信封与行为检查。
- 方向字段按成对角色计算：同时存在 `sip` 与 `dip` 时必须使用 `access_direct(@__sip,@__dip)|on_fail('unknown')` 输出 `facets.network.direction`；同时存在 `attacker_ip` 与 `victim_ip` 时必须使用对应两端输出 `observation.assertion.attack_direction`。两者语义不同，不能互相复制；只有单端 IP 时不能伪造方向或用另一组角色替代。
- `extensions.source_private` 只放原始字段中没有被 `meta`、`behavior`、`subject/object`、`facets` 或 `observation` 消费的字段；已用于 `occur_time`、`outcome`、对象、断言等标准投影的字段不得重复放入。空值是否输出不作为本门禁条件；普通读取直接 `read`，不要为了过滤空值批量添加 `skip_empty`。

## 固定值与统一写法（所有 package 一致）

| 项 | 统一写法 | 门禁 |
| --- | --- | --- |
| `meta.tenant_id` | 一律直接写 `chars(2092453428448002048)`。不定义、不读取 `__tenant_id`；来源里的租户或账号字段留在 `source_private`。官方样例的 `""` 在本仓不采用 | 非空 |
| `meta.mapping_id` | `<vendor>.<log_type>.behavior.v<N>` 或 `v<N>.<M>`（如 `v2`、`v2.01`），直接写常量；首段沿用同包已有 OML 的前缀，新 package 用 package 名；语义变化必须递增版本，已发布的值不得改 | 格式 `FAIL` |
| OML 头 | `name : <rule 名>`（rule 头 `/` 之后的部分），`rule : <package>/<rule>` 单行写在 `name` 之后；禁止通配符和逗号同行 | `name` 不符 `FAIL` |
| `meta.source_record.record_kind` | 官方五值闭集：`activity`（行为/流量/审计/认证记录）、`finding`（来源检测/安全发现）、`inventory`（清单）、`state`（时点状态）、`remediation`（隔离/阻断/删除等处置记录） | 闭集 `FAIL` |
| 三个时间字段 | `occur_time` 取日志自身发生时间：无时区文本用 `Time::to_ts_zone(8, ms)`，Unix 秒/毫秒用 `Time::from_ts(0) \| Time::to_ts_ms(0)` 或 `Time::to_ts_zone(0, ms)`；`ingest_time` 固定 `read(now)`（采集端入库时间）；`parse_time` 固定 `pipe Now::time() \| Time::to_ts_ms`（本端处理时间） | zone 只能是 0 或 8；三者不得同源 |
| 认证类结果 | 认证/登录是控制点判定，走处置段：成功 `allowed`、被拒/失败 `denied`，并按下条携带 `assertion.conclusion`；不写 `failed`。端口不通等无守门人的失败才是 `failed` | 需结论 |
| 非检测类放行/阻断 | 防火墙放行/丢包、访问控制等没有检测判断的处置：`observation.action=record`，断言里**只放** `conclusion`；检测类才用 `detect/assess` 并带完整断言 | 多余字段 `FAIL` |
| 四类 IP 与官方主客体 | 官方“主客体不等于攻击者/受害者”与本 skill 的四类 IP 固定投影不冲突：只有 sip/dip 时按发起/承受方写 subject/object；有 attacker/victim 时按上文“四类 IP 固定投影”分别写入 assertion，不反写事实层 | — |
| 观察者 | 沿用现状：`observation.observer` 写 `application::<product>` | ref_id 非空 |
| 空值省略 | `carriers`、`message`、未知的 `subject/object` 省略键。`geo`/`system`/`organization` 有查询时仍按内联对象写出。引擎不输出空数组和 `null`；同一对象的成员缩进必须一致，每深一层 4 个空格，`};` 与打开该对象的语句对齐 | 空对象 `FAIL` |

单 rule 调试用 `check_pipeline.py --package <package> --rule <rule>`：只检查 OML 头指向该 rule 的模型，跳过全包覆盖统计，避免其他规则的历史问题拖红；最终交付仍以不带 `--rule` 的全包门禁为准。非 git 目录下 `git_diff_check` 标记 `NOT_RUN`。

## 资料来源边界

来源业务语义先读对应 `org-desc.md`、样本和 WPL；字段枚举缺失时，再按精确 `log_type` 读取 `models/knowledge/alert_cat_level/data.csv` 作为补充证据，并在审计报告中保留查询到的原始值及一、二级分类。SDM 结构与枚举读取本目录的 `contracts/` 和 `schemas/`。该 CSV 是行为建模证据库，不是新 OML 的输出模板。

## 唯一验证入口

```bash
python3 .agents/skills/wpl-oml-standard/scripts/check_pipeline.py \
  --package <package> \
  --sample data/in_dat/<package>/gen.dat \
  --clear-output --run-batch
```

修改 Schema 或校验脚本后，先运行脚本自测：`python3 -m unittest discover -s .agents/skills/wpl-oml-standard/tests`。

`check_pipeline.py` 只启动一次全局 `wpadm check` 和一次 `wparse batch`，在同一进程完成 WPL/OML 静态检查、I–N 证据检查、all/raw 数量与原文相关性、新行为 Schema、枚举、ref_id、时间戳、Doris 物理投影和 diff 门禁。Doris 只校验 `sdm2_log.sdm_event_behavior`：逐条模拟当前 Routine Load 的 JSONPath 投影，检查必填列、VARCHAR 长度、秒/毫秒到 `DATETIME(3)` 的可转换性和 VARIANT 载荷；禁止再校验或引用旧 `sdm_event`。它只修改 source 的 `file` 参数指向样本；`--clear-output` 清空 `data/out_dat/all.json`、`raw_log.json` 后保留本轮结果供核对。

数量门禁按 `业务输出 + ignore 规则族命中 = 输入`、`raw = 业务输出` 校验；`ignore`、`ignore_v2`、`ignore_other` 等明确忽略路由不应被误报为解析丢失。

默认会对样本每个非空行调用本地 debug parse 获取 I–N 证据，并在报告中保留每行命中、字段、值和运行时类型摘要；只有明确使用 `--skip-parse` 才跳过并标记 `NOT_RUN`。远程解析必须显式加 `--allow-remote`。解析证据文件默认在报告后清理，需要人工留档时加 `--keep-evidence`。需要长期保存字段清单时运行 `scripts/generate_source_field_summaries.py`，结果写入 `references/source-guides/parsed-fields/`。

门禁状态只有：`OK`、`FAIL`、`NEEDS_INPUT`、`NOT_RUN`。数据库无命中是合法空富化；数据库不可用不得伪造资产/地理值。

## 支持资料

- 官方行为内容判定（层次/五类/结果三段/主客体，含与本仓口径的冲突和规范缺口）：[`references/behavior-judgement.md`](references/behavior-judgement.md)
- OML/WPL 固定骨架（段落顺序、槽位和统一写法）：[`references/templates/oml-skeleton.oml`](references/templates/oml-skeleton.oml)、[`references/templates/wpl-skeleton.wpl`](references/templates/wpl-skeleton.wpl)；生成新规则必须从骨架出发，不得照抄同包旧 OML。
- 总体流程和 I–N：[`references/workflow.md`](references/workflow.md)
- 新物理行为标准：[`references/new-standard.md`](references/new-standard.md)
- 官方逻辑字段与物理列目录（SDM2 行为信封）：[`references/sdm2-log-standard-catalog.md`](references/sdm2-log-standard-catalog.md)
- 运行日志 `log_record`（v2.0 统一单表）：[`references/runtime-log-standard-catalog.md`](references/runtime-log-standard-catalog.md)、[`templates/oml-log-record-skeleton.oml`](references/templates/oml-log-record-skeleton.oml)
- Agent 指标帧：[`references/metrics-standard-catalog.md`](references/metrics-standard-catalog.md)、[`templates/oml-metrics-skeleton.oml`](references/templates/oml-metrics-skeleton.oml)
- 迁移摘要：[`references/migration-sdm-event-behavior.md`](references/migration-sdm-event-behavior.md)
- WPL 完整手册（实测语法、类型、时间、预处理、失败排查；写 WPL 前必读）：[`references/wpl-language.md`](references/wpl-language.md)
- WPL/OML 语法与富化：[`references/wpl-oml-syntax.md`](references/wpl-oml-syntax.md)
- 新增字段脱敏检查（只约束未来新增字段）：[`references/field-redaction.md`](references/field-redaction.md)
- Kafka 物理行为 Schema：[`references/schemas/sdm-event-behavior-kafka.schema.json`](references/schemas/sdm-event-behavior-kafka.schema.json)
- 官方行为枚举/操作、行为表 DDL/Routine Load，以及 `log_record` Schema 与 DDL：[`references/contracts/`](references/contracts/)
- 厂商源字段归档（含文档枚举、样本值和 `alert_cat_level` 补充证据）：[`references/source-guides/README.md`](references/source-guides/README.md)
- 全量来源证据到 SDM2 目标映射：[`references/source-guides/sdm2-evidence-matrix.md`](references/source-guides/sdm2-evidence-matrix.md)
