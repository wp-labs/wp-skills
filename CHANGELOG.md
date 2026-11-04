# 更新日志

本文件记录 `wpl-oml-simple`（分支 `skill/simple`）的变更。版本号同时记录在 `version.txt` 与 `skills/wpl-oml-simple/skill.json`。

## 1.0.0

首个正式版本。

- 面向客户的简单版本：根据原始日志写 WPL 解析规则和简单 OML 字段映射，不含地理位置、资产富化。
- 基于原 `wpl-rule-check` 精简而来，用 `wpl-check` 做语法检查和样本匹配验证。
- 修正与实测不符的说明：末尾取整行剩余文本的字段需要写结束符；字段类型拿不准时默认 `chars`，不使用引擎不支持的 `email`、`url`、`domain`。
- 移除对 `wp-deploy` 的转交说明。
- 新增“多个 skill 并存时”约定：同时装了多个 `wpl-oml-*` 且用户未点名时，先询问使用哪个。
- 改名自 `wpl-rule-check`。
- 固定测试目录为 `~/wpl-oml/<日志来源简称>/`，验证只跑两条 `wpl-check`，最多重试 3 次，最终回复原样打印 WPL 与 OML。
- 新增访问日志（CLF 风格）固定写法：定界取引号和方括号、转义引号用预处理、`-` 字段用 `chars`。
- 新增硬性边界：只依据原始日志和本 skill 自带资料，禁止扫描、读取用户的其他项目和目录，也不用 `find`、`grep` 等去找已有规则当参考。
- 明确禁止在家目录或工作区用 `pwd`、`rg`、`find` 按 `AGENTS.md`、`org-desc.md`、`*wpl*`、`*oml*`、厂商名搜参考。
- 同步共用最短路径、形态速查、CLI 能力表：`wpl-check` 不认注解、禁止探测 help、两条检查分开跑、工具调用设上限。
- 形态速查按真实样本补全，细节见 `references/form-recipes.md`，默认不再读长手册。
- 删除旧手册：`wpl-language-core`、`oml-language-core`、`wpl-production-patterns`、`oml-enrichment-patterns`、`wpl-check-workflow`。
- 新增“简单优先”约束：一次写对，OML 只做字段映射，不运行批量验证、不写脚本、不做富化和多层对象。
- WPL 改为精简写法：只取需要的字段，其余用跳过项；请求行整段取一个字段；默认不写 copy_raw 和 tag 注解；给出访问日志标准写法，浏览器 UA 用 http/agent，其他用 chars。
- OML 头部只保留必要字段，注解相关字段仅在 WPL 加了注解时才写。
- JSON/KV 日志：WPL 声明样本里没有但常见的标准字段；OML 为所有声明过的字段写映射（如 `attack_ip`），不加默认值，缺失时不输出、有数据时自动输出。
- 形态速查新增自定义分隔符 `|!` 写法、过滤函数边界（`f_chars_has` 是整值相等）、注解一行写法；WPL/OML 必须多行缩进；失败不得声称通过。
