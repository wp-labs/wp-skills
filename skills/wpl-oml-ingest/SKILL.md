---
name: wpl-oml-ingest
description: 只做采集端：接收原始日志，编写来源 WPL 和平铺 OML（只做简单映射，不含地理位置、资产富化），保证业务与原文双路输出并通过 TCP 传给下游富化端。处理新增或修复的日志来源时使用。
---

## 多个 skill 并存时

本仓库按分支提供四种互不相同的 skill，正常情况下一个环境只安装其中一个：

- `wpl-oml-standard`：一次完成 WPL 解析与 SDM2 标准 OML，含地理位置、资产富化
- `wpl-oml-ingest`：只做采集端：来源 WPL、平铺 OML、业务与原文双路、传输给富化端（本 skill）
- `wpl-oml-enrich`：只做富化端：接收平铺 JSON，做 log_type 路由与 SDM2 标准 OML 富化
- `wpl-oml-simple`：面向客户：简单 WPL 解析加简单 OML 映射，不含地理位置与资产富化

如果当前环境同时装了多个 `wpl-oml-*`，而用户没有点名使用哪一个，先问用户“这次用哪个 skill 生成规则”，得到答复后再继续；不要自行猜测。用户已经点名时直接使用被点名的 skill。

## 硬性边界：只依赖本 skill 的资料，禁止扫描

分析和写规则只依据：用户粘贴的原始日志、用户**点名给出的单个文件路径**、本 skill 的 `SKILL.md` 和 `references/`。没有点名路径时，连当前工作区也不盘点。

**禁止的操作：**
- 列出或搜索家目录、工作区根、`/Users`、`$HOME`、`~`、当前用户名目录：`pwd`、`ls`、`rg`、`find`、List/Explore/Glob。
- 把读 SKILL 和任何 `pwd`/`ls`/`rg` 写在同一条命令里。
- `command -v`、`which`、`--help`；写 `work-log.md`。

读完 SKILL 后直接写 `~/wpl-oml/<package>/` 三个文件，不要先探索工作区。**若已经误扫：** 丢掉结果，不要道歉结束，立刻写文件继续。

## 最短路径（没有目标工程时，目标 2 分钟内完成）

思考只做三步：看样本形态 → 写来源 WPL 和平铺 OML → 验证。不要复述资料，不要列目录，不要写工作记录。

1. 按形态速查写 WPL；OML 只平铺来源字段并注入链路字段，不做地理位置/资产富化。
2. 只允许再读 1 个文件：`references/form-recipes.md`。
3. 写入 `~/wpl-oml/<package>/`。`wpl-check` **不认** `#[tag]` / `#[copy_event_parse]`，检查时去掉注解，交付文件保留注解。两条检查分开跑：
   - `wpl-check syntax <去注解的wpl>`
   - `wpl-check sample --print <去注解的wpl> sample.dat`
4. 失败只改一处，最多 3 次。 第一次失败先对照 `references/form-recipes.md` 的分隔符、过滤边界、注解格式，不要自己猜转义。
   - **格式**：WPL、OML 必须多行缩进，每个字段一行，4 空格缩进，禁止压成一行。
   - 3 次仍失败：交付当前文件并写明卡在哪条报错，不要声称通过。
   - 打印数据类型、目录、完整 WPL、完整 OML、验证结果。
5. 工具预算：写文件 + 两次检查 + 至多 3 次修正。

### 形态速查（细节见 `references/form-recipes.md`）

| 样本特征 | 形态 | WPL |
|---|---|---|
| `{` 开头 | 纯 JSON | `( json(...) )` |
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

- `#[tag(..., copy_event_parse(rule: "raw_log/raw_log"))]` 写在 **rule 上一行、package 内**。
- 判别管道贴在 `json(...)` 或 `kvarr(...)` 后面。
- 被遮盖或含 `xxx` 的地址用 `chars` / `array/chars`；列表用 `array/chars`，不要用裸 `array`。

## CLI 能力（已确认，禁止再探测）

本机默认已有 `wpl-check`、`wparse`、`wpadm`。不要 `command -v`、`which`、`--help`。

| 场景 | 命令 | 不要做 |
|---|---|---|
| 无目标工程 | 只跑两条 `wpl-check` | 不要 `wpadm`、不要 `wparse batch`、不要 `wproj init` |
| 有目标工程 | 按本 skill 的样本与联调约定验证 | 不要先跑 `--help` |
| 报 invalid keyword 且指向 `#` | 去掉注解再查 | 不要改 `--rule` / `--auto` 反复试 |
| 独立目录 `wpadm check` 报 load engine config failed | 预期失败，忽略 | 不要为此初始化工程 |

# ingest：采集与统一化规则

此分支只负责接收原始 UDP、TCP、Kafka 等日志，提取来源字段，注入最少链路字段与标签，并把业务 JSON 和原文 JSON 送给 enrich。只有用户点名了目标工程和 package 时，才读该仓库的 `readme.md`、`parse.wpl`、`adm.oml` 和样本；否则只按用户粘贴的日志和本 skill 资料编写。

## 编写规则

- WPL 中 `json(...)` 的字段清单始终逐项换行，每行一个字段；即使只有 `schema`、`agent`、`ts`、`seq`、`family`、`unit` 这类公共头字段，也不要写成行内清单。
1. 从原始样本确认日志格式、来源字段、类型和值。有用户点名的 `org-desc.md` 才读。写 WPL 前最多再读 `references/form-recipes.md`，不要读 `source-guides/` 或翻其他 package。样本不能确定字段时按 `chars` 取，不编造。
2. 在 ingest 的 WPL 中识别日志并提取全部可确认来源字段。来源字段保持原名和原值，不为了 enrich 的目标模型做类型转换或重命名；与链路保留字段冲突时用 `source_*` 保存来源值。特殊 HTTP 编码只在真实样本证明需要时处理，不额外套 `json_unescape` 或 `__ab_*` 中转字段。
3. 在 ingest 的 OML 中平铺来源字段，注入 `event_id`、`dev_ip`、`tenant_id`、唯一传输路由 `log_type`、`log_desc` 和原规则标签。不要输出 `fields`、`record`、版本号、`wpl_rule` 或 SDM 行为信封。`event_id` 取接入链路生成值，业务消息与原文消息必须相同。来源自己的同名标识保存在 `source_event_id` 等来源字段。
4. ingest 的 `ignore` 是主要过滤点。非 ignore 日志应同时产生平铺业务消息和原文消息，由 `topology/sinks/business.d/parsed.toml` 与 `raw.toml` 以 TCP JSON line 发送给 enrich。不要在 ingest 写 GeoIP、LDM2、资产或其他知识库查询。
5. 新增字段时，按 `references/field-redaction.md` 判断是否需要脱敏，并保留下游关联必需的精确值。只约束新增字段，不批量回溯历史字段；不要在报告中写出真实凭据。

## ref_id 分工

ingest 不写 `ref_id`、`subject/object`、`carriers` 或任何 SDM 行为信封。ingest 只保证每条业务 OML 有 `dev_ip = read(wp_src_ip)`（旁路 `raw_log`、指标帧和各包 `ignore` 可无）。`dev_ip` 是采集设备地址，不代替行为主体、攻击者或对端 IP；日志正文里的 `src_ip`/`addr` 等保持原名平铺。

本机 `endpoint::{dev_ip}`、观察者、主体受事均由 enrich 生成。ingest 只保留正文字段，不负责 `host`/`endpoint`/`application` 这类实体前缀。

## package 与标签约定

- package 前只保留一行说明日志总类的注释；有 `#[...]` 时注释放在注解上方。rule 内不写解释性注释，具体日志内容用简洁的 `log_desc` 表达，不写“兜底”“按某字段路由”等实现细节。
- rule 名必须与其 `log_type` 完全一致。主机 auditd 细类统一位于 `kernel_system_host` 包，内核规则放在 `kernel_system` 包；ignore 留在 `kernel_system_host` 包。其他规则使用含义明确的 `<package>_<具体类型>` 小写下划线名称；不要使用含义不足的 `log`、`raw` 等单词独自命名，也不要把历史后缀 `*_raw` 用作“日志”泛称。
- 同一来源有多种已知类型时，先写明确匹配规则，再为剩余类型写范围受限的 `#[late]`。一个 package 只有一条规则时不要加 `late`；有多个规则也只在明确需要兜底时使用。容器日志按 `container/name` 区分已知工作负载，未知容器用受限的 `late` 保留 `log`；服务原文按真实格式完整保留，不混入上下文或截断样本。
- 单规则 OML 放在 `models/oml/<package>/<完整 rule 名>/adm.oml`，其 `rule` 绑定为 `<package>/<完整 rule 名>`；只有通配 OML 才放在 package 根目录。OML 字段先按 `schema`、`agent`、`ts`、`seq`、`family`、`unit`，再按链路与设备字段、规则专有字段的顺序编排；不存在的来源字段不补造。

- 业务 package 没有 `ignore` 时，在 package 注解中写 `copy_event_parse(rule: "raw_log/raw_log")`；包含 `ignore` 时，只在业务 rule 的注解中配置复制，避免被忽略的日志仍进入原文流。`raw_log` 不能复制自身。WPL 不支持把 `tag` 与 `copy_event_parse` 拆成两条相邻注解，二者在同一条 `#[...]` 中声明。
- `dev_vendor`、`dev_name`、`dev_type` 只在整个 package 值相同且语义确定时上提到 package；不同的值保留在各 rule。当前 Wist Agent 主机来源为 `dev_vendor = Wist Agent`、`dev_type = 主机日志`，容器来源为 `dev_type = 容器日志`；指标和事实帧各有自己的 `dev_type`。原文旁路不补造设备标签。
- 业务 rule 名与 `log_type` 相同，均为带 package 前缀的小写下划线名称，且全局唯一；`log_desc` 保留在 rule，用于说明该规则的具体内容。改动既有 `log_type` 时同步更新 enrich 的 WPL 路由与样本。

### Agent 指标帧既有契约

- `models/wpl/agent_uplink/parse.wpl` 的 `agent_uplink_metrics_frame` 规则已提取指标名、标签字段以及 `values`、`timestamps`；仅更新技能说明或 OML 时，不要顺带修改此 WPL。
- `models/oml/agent_uplink/agent_uplink_metrics_frame/adm.oml` 同时保留平铺的 `metric_*`、`metric_values`、`metric_timestamps` 字段，并输出 VictoriaMetrics 导入形状的 `metric`、`values`、`timestamps`。这两种表示服务不同消费方，属于有意的并存映射；调整该规则时需保留两边字段来源的一致性。
- 用户只要求更新技能或指定 OML 时，严格限定变更范围；除非用户明确要求，不改对应 WPL、样本或路由。

## 样本与验证

- 每条新规则保留能明显区分格式或分支的完整正向样本，优先覆盖不同类型；截断、上下文行和人为改写的样本不得混入。维护 `models/wpl/**/sample.dat` 后，将所有 sample 文件中的非空原文逐行去重汇总到 `data/in_dat/gen.dat`，保留一行一条日志。`gen.dat` 是批量联调输入，不替代各 package 的 sample。
- 汇总样本要逐条确认命中的业务 rule；报告每条规则的命中数，以及输入、业务、原文、ignore、default、miss、error 计数。对未命中或意外命中的样本定位原文和规则原因；不能仅凭总数相等认定全规则覆盖。

- 对目标 package 的真实样本检查 WPL 命中规则、字段名、值与运行时类型；确认 ingest OML 没有漏投影或改写来源值。执行 `wpadm check --only-fail`。
- 联调时运行 `wparse daemon`。本地可启用 `a_udp_samples_01` 测试输入，超过 UDP 单包大小的样本改用 ingest TCP 输入。检查 ingest 的两条输出、enrich 的接收及相同 `event_id`，并确认原文未增加转义层。
- 批量覆盖多个厂商时统计输入、业务、原文、ignore、default、miss、error；对漏命中和多命中逐条定位。ingest 的通过条件是来源字段完整、平铺、原文完整和双路关联正确。enrich 的富化结果由 enrich 分支验证。

不要调用旧的单仓 SDM `check_pipeline.py` 作为 ingest 的验收门禁；它校验的行为信封、知识库和 Doris 投影不属于 ingest 的输出契约。
