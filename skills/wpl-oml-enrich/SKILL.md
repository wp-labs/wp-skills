---
name: wpl-oml-enrich
description: 只做富化端：接收采集端的平铺 JSON，按 log_type 编写 WPL 路由，编写 SDM2 标准 OML 并完成 GeoIP、LDM2、资产富化，验证业务与原文输出。原始协议解析和字段采集不在此处理。
---

## 多个 skill 并存时

本仓库按分支提供四种互不相同的 skill，正常情况下一个环境只安装其中一个：

- `wpl-oml-standard`：一次完成 WPL 解析与 SDM2 标准 OML，含地理位置、资产富化
- `wpl-oml-ingest`：只做采集端：来源 WPL、平铺 OML、业务与原文双路、传输给富化端
- `wpl-oml-enrich`：只做富化端：接收平铺 JSON，做 log_type 路由与 SDM2 标准 OML 富化（本 skill）
- `wpl-oml-simple`：面向客户：简单 WPL 解析加简单 OML 映射，不含地理位置与资产富化

如果当前环境同时装了多个 `wpl-oml-*`，而用户没有点名使用哪一个，先问用户“这次用哪个 skill 生成规则”，得到答复后再继续；不要自行猜测。用户已经点名时直接使用被点名的 skill。

## 硬性边界：只依赖本 skill 的资料，禁止扫描

分析和写规则只依据：用户粘贴的平铺 JSON、用户**点名给出的单个文件路径**、本 skill 的 `SKILL.md` 和 `references/`。没有点名路径时，连当前工作区也不盘点。

**禁止的操作：**
- 列出或搜索家目录、工作区根、`/Users`、`$HOME`、`~`、当前用户名目录：`pwd`、`ls`、`rg`、`find`、List/Explore/Glob。
- 把读 SKILL 和任何 `pwd`/`ls`/`rg` 写在同一条命令里。
- `command -v`、`which`、`--help`；写 `work-log.md`。

读完 SKILL 后直接写 `~/wpl-oml/<package>/` 三个文件，不要先探索工作区。**若已经误扫：** 丢掉结果，不要道歉结束，立刻写文件继续。

## 最短路径（没有目标工程时，目标 2 分钟内完成）

思考只做三步：看平铺 JSON → 写路由 WPL 和标准 OML → 验证。不要复述资料，不要列目录，不要写工作记录。

1. WPL 用 `json(...)` 取已有平铺字段，`| f_chars_has(log_type, 值)` 路由。OML 默认按行为速查写 SDM2 信封；用户点名了 `log_record` / 指标 时换对应骨架。
2. 只允许再读：默认 `references/templates/oml-skeleton.oml`；用户点名了 `log_record` 或指标时换对应骨架（形态拿不准再加 `references/form-recipes.md`），最多 2 个。
3. 写入 `~/wpl-oml/<package>/`。`wpl-check` **不认** `#[tag]` / `#[copy_event_parse]`，检查时去掉注解。两条检查分开跑：
   - `wpl-check syntax <去注解的wpl>`
   - `wpl-check sample --print <去注解的wpl> sample.dat`
4. 失败只改一处，最多 3 次。 第一次失败先对照 `references/form-recipes.md` 的分隔符、过滤边界、注解格式，不要自己猜转义。
   - **格式**：WPL、OML 必须多行缩进，每个字段一行，4 空格缩进，禁止压成一行。
   - 3 次仍失败：交付当前文件并写明卡在哪条报错，不要声称通过。
   - 打印数据类型、目录、完整 WPL、完整 OML、验证结果。
5. 工具预算：写文件 + 两次检查 + 至多 3 次修正。无工程不跑 `wpadm` / `batch`。

### 形态速查（细节见 `references/form-recipes.md`）

采集端已平铺时，WPL 固定为 `( json(逐行字段...) | f_chars_has(log_type, 传输值) )`。若用户给的仍是原始日志，按下表写，不要去别的工程找 ingest 的输出。

| 样本特征 | 形态 | WPL |
|---|---|---|
| `{` 开头 | 纯 JSON | `( json(...) \| f_chars_has(log_type, 值) )` |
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

- 被遮盖或含 `xxx` 的地址用 `chars` / `array/chars`，不要用 `ip`，也不做 GeoIP。
- 列表用 `array/chars`，不要用裸 `array`。

### 行为速查

| 样本 | category | layer / type / operation | outcome |
|---|---|---|---|
| 登录且 Success/成功 | auth | application / read / logon | allowed |
| 登录失败、拒绝 | auth | application / read / logon | denied |
| WAF/IDS 拦截、拒绝 | alert | application / read / detect | denied |
| 访问日志、放行流量 | network | application / read 或 flow | observed |

看不出结果用 `unknown`。认证成功走 `allowed`，不要用 `success`。

## CLI 能力（已确认，禁止再探测）

本机默认已有 `wpl-check`、`wparse`、`wpadm`。不要 `command -v`、`which`、`--help`。

| 场景 | 命令 | 不要做 |
|---|---|---|
| 无目标工程 | 只跑两条 `wpl-check` | 不要 `wpadm`、不要 `wparse batch`、不要 `wproj init` |
| 有目标工程 | 按本 skill 联调约定验证 | 不要先跑 `--help` |
| 报 invalid keyword 且指向 `#` | 去掉注解再查 | 不要改 `--rule` / `--auto` 反复试 |
| 独立目录 `wpadm check` 报 load engine config failed | 预期失败，忽略 | 不要为此初始化工程 |

# enrich：路由、富化与输出

此分支接收 ingest 通过 TCP JSON line 发送的业务消息和原文消息。只有用户点名了目标工程和 package 时，才读该仓库的 `readme.md`、`parse.wpl`、`adm.oml` 和平铺样本；否则只按用户粘贴的 JSON 和本 skill 资料编写。

## 输出域分流

写规则时以用户点名的规范为准。没点名就默认 SDM2，不要根据样本形态自行改走 `log_record` / 指标，也不要为此询问用户。三套规范互不混写。`app_log` / `infra_log` 已合并回 `log_record`，点到旧名也按 `log_record` 写。

用户说法识别（点名了才换域）：

| 用户点名 | 输出域 | 规范与骨架 |
|---|---|---|
| 未点名；或 `sdm2` / SDM2 / 行为 / 安全行为 | `sdm2_log.sdm_event_behavior`（+ `raw_log` 1:1） | `references/sdm2-log-standard-catalog.md`、`templates/oml-skeleton.oml` |
| `log_record` / 运行日志 / `app_log` / `infra_log` / 应用日志 / 组件日志 | `runtime_log.log_record`（v2.0） | `references/runtime-log-standard-catalog.md`、`templates/oml-log-record-skeleton.oml` |
| 指标 / metrics / `agent_uplink_metrics_frame` | VictoriaMetrics 导入形状 | `references/metrics-standard-catalog.md`、`templates/oml-metrics-skeleton.oml`；`name`/`rule` 固定 `agent_uplink_metrics_frame` / `agent_uplink/agent_uplink_metrics_frame` |

运行日志与指标帧不要写 `meta`/`event_kind`/`behavior`，不要做 GeoIP/资产。指标帧不要补 `dev_ip`。高危 DDL / 鉴权失败仅在用户点名双出或同时点名 `log_record` 与 SDM2 时一源双出，同一 `raw_id`。

## 编写规则

- WPL 中 `json(...)` 的字段清单始终逐项换行，每行一个字段；即使只有 `schema`、`agent`、`ts`、`seq`、`family`、`unit` 这类公共头字段，也不要写成行内清单。
1. enrich 的 WPL 用 `json()` 直接提取 ingest 已提供的平铺字段。单个 `log_type` 用 `f_chars_has(log_type, ...)`，一条规则接收多个传输值时用 `f_chars_in`。不要按 `type` 或 `wpl_rule` 路由，也不要引入 `__ab_*` 字段。按实际输入字段选 `chars`、`digit`、`array`、`time` 或 `time_timestamp`；时间类型需与 OML 转换一致。字段从 ingest 的 JSON 直接读取，不为常规 JSON 再套 `json_unescape`；只有真实 HTTP 等样本证明存在额外转义时才针对该字段解码。
2. 业务 OML 按用户点名的输出域生成（未点名默认 SDM2 信封并在 enrich 完成 GeoIP、LDM2、资产富化）。点名运行日志则走 `log_record` 扁平载荷；点名指标则走 `oml-metrics-skeleton.oml`。行为域先按本文件行为速查确认语义；无工程时不要读 `source-guides/`。地址被遮盖时不做 GeoIP。没有字段或知识库证据时说明缺口，不伪造富化值。
3. `event_id` 必须从 ingest 消息传递至 enrich 业务事件和原文事件；不能重新生成。`dev_ip` 是采集设备地址，不拿它代替行为主体或攻击者地址。原文消息按 `raw_log` 路由并保留 `raw_msg` 原值；enrich 的 `ignore` 只用于扩展与兜底。
4. 三个时间字段分工固定，不得混用：`occur_time` 取日志自身发生时间（`log_time`、`observed_at`、`create_time` 等），无时区文本用 `Time::to_ts_zone(8, ms)`，Unix 秒用 `Time::from_ts(0) | Time::to_ts_ms(0)` 或 `Time::to_ts_zone(0, ms)`；`ingest_time` 固定 `read(now)`，取 A 侧入库时间；`parse_time` 固定 `pipe Now::time() | Time::to_ts_ms`，取 B 侧处理时间。`occur_time` 与 `ingest_time` 不得同读一个字段。跨目录类型不同时不套用：`log_time` 若在 WPL 声明为 `chars`，`Time::` 转换会静默失效，应改 `digit@log_time`。资产查询遇到同 IP 多条并列命中时需固定且有业务依据的排序，不能为了匹配某次旧输出而硬编码 IP。

## ref_id 规范

enrich 生成全部 `ref_id`，ingest 只给 `dev_ip`，enrich 不读 `wp_src_ip`。

1. 本机一句话：`__device_ref = fmt("endpoint::{dev_ip}", @dev_ip)`，不要先 `__device_ip = read(dev_ip)` 再 fmt。`meta.data_source.instance_id` 写 `read(dev_ip)`（纯 IP）；本机进信封时用 `read(__device_ref)`，详情 `endpoint.ip = read(dev_ip)`。除旁路 `raw_log`、指标帧外，业务 OML 都必须读 ingest 的 `dev_ip`。
2. 观察者写 `application::{agent}`（没有 `agent` 时用产品名）。观察者是软件，不用 `endpoint::{dev_ip}` 或 `device::`，避免与本机撞号。
3. 本仓不使用 `host::`：没有稳定主机名，同一台机器不再开第二个前缀；`host` 仍属于 SDM，只是本仓没有它独立主键的场景。
4. 原文通信 IP（`src_ip`/`dest_ip`/`addr`/`hostip` 等）有值才按行为语义写 subject/object，空或 `?` 就省略该实体，不用 `dev_ip` 冒充对端。exe/path/账号用 `process` / `file` / `account`。
5. 本地系统事件且没有更好的受事时，object 用 `__device_ref`；同一 `ref_id` 只出现在 subject、object、carriers 其中一处。本机常用 `carrier_role=origin` + `__device_ref` 作承载；流量 sip/dip 已占满 subject/object 时，本机只留 `instance_id` 和 observer。
6. 禁止：`__device_ip` 中转、`host::{hostname|agent}`、`option:[dev_ip, agent]`、伪造 ingest 没有的键（多数 audit 没有 `source_ip`）、observer 和本机共用 `endpoint::{dev_ip}`。

## ingest / enrich 路由命名

- enrich 的 WPL package 与 ingest 的 package 对齐；主机 auditd 细类统一位于 `kernel_system_host` 包，`kernel_system_host_kernel` 放在 `kernel_system` 包；每条业务 rule 的名字和筛选的 ingest `log_type` 完全相同，不保留 `journald_json`、无具体含义的 `*_raw` 泛称，以及单独的 `auditd_marker` 或 `nftables_config_line` 等旧 package 命名；确实承载未结构化原文的规则可使用有明确语义的 `_raw` 后缀。相同 `log_type` 在 enrich 只能由一个目标业务规则接收。
- 单规则 OML 的目录、`name` 与 WPL rule 名一致：`models/oml/<package>/<完整 rule 名>/adm.oml`，头部 `rule : <package>/<完整 rule 名>`。通配 OML 留在 package 根目录。改名后同步检查 sink 的 OML 选择列表、样本和文档，并清除迁移遗留的空目录及只含 `.DS_Store` 的目录。
- `raw_log/raw_log` 是独立技术规则，不按业务包重命名；原文输出保留 ingest 的 `event_id` 和 `raw_msg` 字节语义，不增加一层 JSON 转义。

enrich 的 WPL 匹配值、样本和输出路由必须与 ingest 同步；历史 `mapping_id` 是独立的稳定标识，不因传输 `log_type` 改名而重写。

## 验证

- ingest 的 `data/in_dat/gen.dat` 应包含全部 `models/wpl/**/sample.dat` 的完整非空原文。用这组输入验证 ingest→enrich 两路：业务和原文都能到 enrich，逐条关联的 `event_id` 完全相同，原文保持一致；按规则统计命中，确认没有漏掉新增类型。

- 执行 `wpadm check --only-fail`，再用 ingest→enrich 的 `wparse daemon` 联调目标样本。检查业务条数、原文条数、ignore/default/miss/error、同一 `event_id`，以及原文内容无额外转义。
- 与原项目 `data/out_dat` 按 package 和稳定业务键配对比较，不能依赖输出顺序。逐字段区分运行时字段（如 `ingest_time`）、转义差异、缺失与显式 `null`、知识库命中差异和其他实质差异；对无法一致的行保留可人工分析的样本定位与字段值。
- 修改时间或富化规则时重点核对 `occur_time`、源 IP 与目标 IP 的资产/GeoIP 对应关系。已知旧输出可能因资产视图并列命中而不稳定；报告原因和数量，不能把它隐瞒为完全一致。

旧的单仓 `check_pipeline.py` 假定直接接收原始日志并校验 `all.json/raw_log.json`，不作为本分支的唯一验收入口。当前本地输出见 `topology/sinks/business.d/parsed.toml` 与 `raw.toml`；生产 Doris sink 以实际部署配置为准。

## 支持资料

- SDM2 行为信封：[`references/sdm2-log-standard-catalog.md`](references/sdm2-log-standard-catalog.md)、[`templates/oml-skeleton.oml`](references/templates/oml-skeleton.oml)
- 运行日志 `log_record`（v2.0 统一单表）：[`references/runtime-log-standard-catalog.md`](references/runtime-log-standard-catalog.md)、[`templates/oml-log-record-skeleton.oml`](references/templates/oml-log-record-skeleton.oml)
- Agent 指标帧：[`references/metrics-standard-catalog.md`](references/metrics-standard-catalog.md)、[`templates/oml-metrics-skeleton.oml`](references/templates/oml-metrics-skeleton.oml)
- 行为判定与物理信封：[`references/behavior-judgement.md`](references/behavior-judgement.md)、[`references/new-standard.md`](references/new-standard.md)
- JSON Schema / DDL：[`references/contracts/`](references/contracts/)（含 `log-record.schema.json`、`010_log_record.sql`、`011_routine_load_log_record.sql`）
