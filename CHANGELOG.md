# 更新日志

本文件记录 `wpl-oml-standard`（分支 `skill/standard`）的变更。版本号同时记录在 `version.txt` 与 `skills/wpl-oml-standard/skill.json`。

## 1.2.0

运行日志改回统一单表 `runtime_log.log_record`（v2.0）。

- `app_log` / `infra_log` 已合并；输出域只剩三套：SDM2、`log_record`、指标/metrics。
- 用户点名 `app_log` / `infra_log` 时仍按 `log_record` 写，不拆表。
- 同步官网 24 列、`log_domain`（含 `infra`）、`extra` 槽位，以及 `log-record.schema.json`、`010`/`011` DDL。

## 1.1.0

同步官网运行日志与指标输出域。

- 写规则时由用户点名规范（`app_log` / `infra_log` / 指标 / SDM2）；未点名默认 SDM2，不按样本形态自行换域。
- 废止 `log_record`：运行日志改为 `runtime_log.app_log`（v2.0）与 `runtime_log.infra_log`（v1.0），目录见 `references/runtime-log-standard-catalog.md`。
- 新增 Agent 指标帧规范（VictoriaMetrics 导入形状）与固定规则 `agent_uplink/agent_uplink_metrics_frame`。
- SDM2 行为信封仍用 `sdm2-log-standard-catalog.md`，与运行日志、指标帧分域，禁止混写。
- 补充 `oml-app-log` / `oml-infra-log` / `oml-metrics` 骨架，以及 app-log / infra-log JSON Schema 与 Doris DDL。

## 1.0.0

首个正式版本。

- 从原单仓规则 skill 拆出，作为“WPL 解析加 SDM2 标准 OML（含地理位置、资产富化）”的完整链路版本。
- 内置 package 级 batch 门禁：静态检查、Schema、业务与原文双路数量、枚举、富化状态。
- 新增 WPL 实测手册（类型选择、时间格式、预处理、常见失败排查），并增加 WPL 静态检查阶段。
- 字段类型拿不准时默认 `chars`，常用类型与现有规则一致。
- 新增“多个 skill 并存时”约定：同时装了多个 `wpl-oml-*` 且用户未点名时，先询问使用哪个。
- 改名自 `wpl-rule-check`。
- 新增硬性边界：只依赖本 skill 自带资料和用户指定的目标文件，禁止扫描其他项目或翻找已有规则当模板。
- 用户没给目标工程、package 或 `org-desc.md` 时，按样本和本 skill 资料自己分析和编写，写入 `~/wpl-oml/<package>/`，不要询问，不要输出 `NEEDS_INPUT`。
- 明确禁止在家目录或工作区用 `pwd`、`rg`、`find` 按 `AGENTS.md`、`org-desc.md`、`*wpl*`、`*oml*`、厂商名搜参考。
- 增加最短路径和 CLI 能力表：禁止探测 `help`/`which`；`wpl-check` 不认注解；无工程不跑 `wpadm`/`batch`；形态与行为速查写进 SKILL，避免读完全部 references；工具调用设上限，禁止写工作记录。
- 按 `models/wpl` 真实样本补全形态速查（纯 JSON、逗号/空格/竖线 KV、syslog 组合、容器包原文、访问日志），细节收敛到 `references/form-recipes.md`；默认不再读长手册。
- 误扫后不得道歉结束：丢弃搜索结果，立刻写三个文件继续完成任务。禁止 List 家目录/工作区根，禁止把读 SKILL 和 ls/rg 写在同一条命令里。
- 描述和默认提示改为「贴日志直接写规则、不先读项目」，避免触发先读规范再扫描；形态速查新增 `|!` 分隔符、过滤边界和注解写法；WPL/OML 必须多行缩进；失败不得声称通过。
