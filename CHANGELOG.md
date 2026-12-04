# 更新日志

本文件记录 `wpl-oml-ingest`（分支 `skill/ingest`）的变更。版本号同时记录在 `version.txt` 与 `skills/wpl-oml-ingest/skill.json`。

## 1.0.0

首个正式版本。

- 从原采集端规则 skill 拆出，只负责 ingest：来源 WPL、平铺 OML、业务与原文双路输出、传给 enrich。
- 约定 package、rule、`log_type` 命名与 `ignore` 过滤方式，约束 OML 字段顺序。
- 内置 WPL 实测手册和新增字段脱敏检查。
- 字段类型拿不准时默认 `chars`。
- 新增“多个 skill 并存时”约定：同时装了多个 `wpl-oml-*` 且用户未点名时，先询问使用哪个。
- 改名自 `wpl-rule-check`。
- 新增硬性边界：只依赖本 skill 自带资料和用户指定的目标文件，禁止扫描其他项目或翻找已有规则当模板。
- 明确禁止在家目录或工作区用 `pwd`、`rg`、`find` 按 `AGENTS.md`、`org-desc.md`、`*wpl*`、`*oml*`、厂商名搜参考。
- 同步共用最短路径、形态速查、CLI 能力表：`wpl-check` 不认注解、禁止探测 help、无工程不跑 `wpadm`、工具调用设上限。
- 形态速查按真实样本补全，细节见 `references/form-recipes.md`。
- 形态速查新增自定义分隔符 `|!` 写法、过滤函数边界（`f_chars_has` 是整值相等）、注解一行写法；WPL/OML 必须多行缩进；失败不得声称通过。
