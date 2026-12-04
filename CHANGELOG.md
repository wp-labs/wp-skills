# 更新日志

本文件记录 `wpl-oml-enrich`（分支 `skill/enrich`）的变更。版本号同时记录在 `version.txt` 与 `skills/wpl-oml-enrich/skill.json`。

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

- 从原富化端规则 skill 拆出，只负责 enrich：接收平铺 JSON，按 `log_type` 路由，生成 SDM2 标准 OML 并做地理位置、LDM2、资产富化。
- 约束 `event_id` 全程透传、原文不增加转义层、时间转换与资产并列命中的排序。
- 验证以采集端输出联调，并与原项目输出按稳定键逐字段对比。
- 新增“多个 skill 并存时”约定：同时装了多个 `wpl-oml-*` 且用户未点名时，先询问使用哪个。
- 改名自 `wpl-rule-check`。
- 新增硬性边界：只依赖本 skill 自带资料和用户指定的目标文件，禁止扫描其他项目或翻找已有规则当模板。
- 明确禁止在家目录或工作区用 `pwd`、`rg`、`find` 按 `AGENTS.md`、`org-desc.md`、`*wpl*`、`*oml*`、厂商名搜参考。
- 同步共用最短路径、形态速查、行为速查、CLI 能力表：`wpl-check` 不认注解、禁止探测 help、无工程不跑 `wpadm`、工具调用设上限。
- 形态速查按真实样本补全，细节见 `references/form-recipes.md`。
- 形态速查新增自定义分隔符 `|!` 写法、过滤函数边界（`f_chars_has` 是整值相等）、注解一行写法；WPL/OML 必须多行缩进；失败不得声称通过。
