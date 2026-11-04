# 行为内容判定（摘自官方 Dayu-SDM 日志标准）

来源：<https://sdm.docs.dy-sec.com/pages/log-standard.html>（页面版本 2026-09-30，契约 2.0）。本文只摘录与 `behavior`、实体、结果判定直接相关的官方条文，不加入本仓自定义解释。官方与本 skill 其他文档冲突的条目见第 6 节，**未经规范设计者确认前不改 OML，也不据此改门禁**。

## 1. 三条轴与层次约束

- 层次 `behavior.layer`：`network` / `system` / `application`。按实际观测层次判别，不按厂商或产品名称推断。
- 层次约束实体域（官方“层次决定实体域”）：

| 层次 | 观测位置 | 主体/客体/载体的典型实体 |
| --- | --- | --- |
| `network` | 网络流量 | `endpoint`（IP、端口、协议、流）、`domain` |
| `system` | 操作系统内 | `process`、`file`、`script`、`certificate`、registry 上下文 |
| `application` | 人与应用 | `user`、`account`、`service`、`application`、`url` |

- 层次与行为类型正交：同一个“读取”可在三层各自成立。

## 2. 行为五类

| `behavior.type` | 判据 | 官方例子 |
| --- | --- | --- |
| `appear` | 新实体从无到有 | 进程启动、文件创建、连接建立 |
| `read` | 数据原地被访问，不换位置、不跨边界 | 读文件、查库、认证 |
| `change` | 已有实体的内容或状态被修改 | 写文件、改配置、提权 |
| `disappear` | 实体从有到无 | 进程退出、文件删除、连接断开 |
| `flow` | 数据跨边界、改变位置 | 网络传输、下载、外传 |

- `read` 与 `flow` 的判据是“取”还是“移”：读取指向越权访问（读敏感数据、查库），流动指向外传、C2 通信、横向移动。边界模糊（如下载文件）由层次裁决：系统层是 `read`，网络层是 `flow`。
- `behavior.operation` 是开放动作名，必须能归入五类（`login`→`read`、`spawn`→`appear`），未归属则不写；**新增推荐值须更新契约，不允许单个接入规则自由造词**。

## 3. 结果 `behavior.outcome`（三段语义，不得混用）

| 段 | 取值 | 何时使用 |
| --- | --- | --- |
| 处置段 | `allowed` / `denied` | 存在访问控制/策略判定（有守门人），站在被判定方视角 |
| 执行段 | `success` / `failed` | 无守门人，看行为自身成败；`success` 须有退出码/执行确认等证据 |
| 记录段 | `observed` / `unknown` | `observed`：仅确认观察到；`unknown`：来源没有结果 |

官方易错对照：

- **登录被拒 = `denied`，不是 `failed`**：认证是控制点判定（处置结果）；端口连不通无守门人，是行为本身 `failed`（执行结果）；流量镜像只是观察到，记 `observed`。
- 来源写 `blocked` 一律按语义归一为 `denied`；`outcome` 不保存阻断动作字面量。
- 来源处置动作（block/allow/alert）进入断言（历史口径写在 `source_finding.action`，现为 `observation.assertion.conclusion`），禁止写 status；`denied/allowed` 缺少该证据视为映射缺陷。
- 原始日志等级写 `meta.source_record.log_level`；来源检测判断的严重度写 `observation.assertion.severity`；行为层没有 severity 字段，两套严重度不混用。

官方五类 × 处置结果示例：

| 类型 | `allowed` | `denied` |
| --- | --- | --- |
| `appear` | 进程启动成功 | 启动被 EDR 阻断 |
| `read` | 读成功 | 认证失败、读被拒 |
| `change` | 修改生效 | 写入被拒 |
| `disappear` | 正常终止 | 会话被强制切断 |
| `flow` | 数据放行 | 防火墙丢包 |

## 4. 主体、客体、载体

- 行为句式：主体（`subject`）通过载体（`carriers[]`）作用于客体（`object`）。
- agency 语义：主体是**行为发起者**，不是“数据来源”；客体是直接作用对象，两者不随数据流向交换。`read` 的数据流向是客体→主体，`change/flow` 是主体→客体，流向由行为类型表达，不靠交换主体客体。
- **`subject/object` 不自动等于攻击者/受害者**；攻防定性只放在 `observation.assertion.attacker[]/victim[]`，断言不反写事实层。
- 身份未采集时整个角色留空，不构造占位对象；多个同等客体优先拆事件。
- 载体是工具/通道（`parent_process`、`script_engine` 等），协议、方向、会话进 `facets`，不进载体。

## 5. 观察与元数据

- `observation.action`：`record`（无检测判断）/ `detect`（必须有 assertion）/ `assess`（必须有 assertion）。每条事件最多一个 observation。
- `meta.data_source.instance_id` 只收采集器/连接器/接入节点；实际产生日志或作出判断的设备/产品实例进 `observation.observer`。
- `meta.data_source.category`：`auth` / `network` / `audit` / `system` / `alert` / `other`，按日志内容性质判别（防火墙攻击告警 = `alert`，纯流量 = `network`），`other` 仅在五类尝试后可用。
- `meta.source_record.record_kind` 是闭集：`activity`（行为活动）、`finding`（来源设备的检测/安全发现）、`inventory`（资产/软件/账号/配置清单）、`state`（时点状态）、`remediation`（隔离/阻断/删除等处置记录）。
- 官方 `event_id` 由平台分配；`log_id` 来源有稳定 ID 填来源 ID，否则与 `event_id` 相同。
- 官方标杆样例在 `https://sdm.docs.dy-sec.com/log-model/examples/<vendor>/<log_type>/`（`README.md`、`*.expected-sdm-event.behavior.json`），覆盖 15 个厂商 106 个类型，可作为金标准对照。

## 6. 官方条文与本仓现行口径的冲突及处置

处置结果（2026-10-09 确认）：C1 沿用现状；C2/C3/C4 采用官方；C5 沿用 skill 的四类 IP 逻辑；C6 沿用现状（省略键，Doris 已验证可写入）；C7 沿用现状；C8 允许 `record` 携带只含 `conclusion` 的断言。具体写法见 `SKILL.md` 的“固定值与统一写法”。G5 已确认：来源本地时间一律为北京时间。G8 由业务决定，不做规定。

| # | 官方条文 | 本仓/本 skill 现状 | 需要确认 |
| --- | --- | --- | --- |
| C1 | `tenant_id` 无可信租户上下文时用空串，不发明租户；官方样例为 `""` | 已确认：一律 `chars(2092453428448002048)`，不使用 `__tenant_id` | 2026-10-09 已确认，官方空串不采用 |
| C2 | `record_kind` 五值闭集 | skill 未列出；OML 只用 `activity`、`finding` | 是否补充 `inventory/state/remediation` 的使用边界 |
| C3 | 登录被拒 `denied`，不是 `failed` | `host_auth_ssh` 等认证失败写 `failed` | 认证失败统一写 `denied` 是否成立 |
| C4 | 身份未采集时角色留空，不构造占位 | skill 要求用稳定设备身份兜底 `ref_id`；旧 `leadsec` 输出 `endpoint::0` | 缺身份时留空还是兜底 |
| C5 | `subject/object` 不自动等于攻击者/受害者 | skill 规定只有 attacker/victim 时它们固定写入 subject/object | 告警类日志仅有攻防 IP 时，subject/object 如何分配 |
| C6 | 官方样例输出 `"carriers": []` 与 `"message": null` | 引擎不输出空数组与 null，OML 只能省略键 | 省略键是否被接受 |
| C7 | 官方样例 `observer` 为 `device`（`ref_id` 可为 null）或 `application` | OML 多写 `application::<product>` | observer 实体类型与 `ref_id` 的统一规则 |
| C8 | `assertion` 仅 detect/assess 必须有；`record` 无断言 | 门禁：`allowed/denied` 必须有 `assertion.conclusion`，`record` 不能带断言 | 非检测类策略放行/阻断（防火墙流量、访问控制）如何同时满足 |

## 7. 官方页面没有给出、需要补充的内容

| # | 缺口 | 影响 |
| --- | --- | --- |
| G1 | 没有按日志类别的 `layer/type/operation` 取值表，只有原则和 3 个样例 | 同一日志不同人写出不同行为语义 |
| G2 | `behavior.operation` 的权威词表（页面称新值须更新契约，但 skill 中只有 `event.type × operation` 的旧字典） | 无法判定自造 operation 是否合规 |
| G3 | `mapping_id` 命名格式（样例为 `<vendor>.<log_type>.behavior.v1`，页面未声明为规则） | 不同人命名不一致 |
| G4 | `data_source.vendor/product` 的取值清单（样例中 tianqing 的 vendor 是 `qax`） | vendor 写法分叉 |
| G5 | 来源本地时间的时区约定（页面只说“设备时间已转 UTC”） | 时区取 0 还是 8 无依据 |
| G6 | `assertion.severity` 的来源值换算表（样例为大写 `HIGH`） | 严重度取值分叉 |
| G7 | 无结果的检测告警（只有处置状态、无成败）取 `observed` 还是 `unknown` | 告警类 outcome 分叉 |
| G8 | 一个 `log_type` 含多种字段布局（如 leadsec `logtype=7/9`）时拆分规则的约定 | 规则拆分方式分叉 |
| G9 | 流量统计、会话起止等未登记 facet 的处理（已知清单见 `new-standard.md`） | 有价值字段只能进 `source_private` |
| G10 | 官方样例 README 仍有旧口径措辞（如 sxf_edr 样例的 `roles.source`） | 对照时容易误读 |
