# wp-skills（分支：skill/standard）

本分支只提供一个 skill：**`wpl-oml-standard`** —— WPL + SDM2 标准 OML（完整链路）。

仓库按分支拆成四种互不相同的规则 skill。每个分支只带自己的那一个，安装哪个由你检出哪个分支决定，安装脚本不需要任何“装哪个”的参数。

## 四个 skill 一览

| 分支 | skill | 负责什么 | 是否做地理位置/资产富化 |
|------|-------|----------|--------------------------|
| `skill/standard` | `wpl-oml-standard` | 一次完成 WPL 解析和 SDM2 标准 OML，并做完整验证 | 做 |
| `skill/ingest` | `wpl-oml-ingest` | 只做采集端：来源 WPL、平铺 OML、业务与原文双路、传给富化端 | 不做 |
| `skill/enrich` | `wpl-oml-enrich` | 只做富化端：接收平铺 JSON，做路由和 SDM2 标准 OML 富化 | 做 |
| `skill/simple` | `wpl-oml-simple` | 面向客户：根据原始日志写简单 WPL 和简单 OML 映射 | 不做 |

`ingest` 与 `enrich` 是同一条链路的上下游：前者负责把原始日志解析并平铺，后者承接它的输出再做标准化和富化。`standard` 则是把两段合在一起的单仓完整版。

## 当前分支：wpl-oml-standard

**负责做什么**：面向规则开发者，在单个仓库里一次完成“原始日志 → WPL 解析 → SDM2 标准 OML → 验证”的完整链路。

**它做了什么**
- 按 `org-desc.md` 与真实样本，生成、审计或修复 `parse.wpl` 与 `adm.oml`。
- 输出 SDM2 行为事件信封，包含地理位置和资产富化，并保留原文双路输出。
- 用 `check_pipeline.py` 一次完成静态检查、Schema、业务与原文双路数量、枚举值、富化状态和 batch 门禁；工具或数据库不可用时如实报告未运行。
- 内置 WPL 实测手册（类型选择、时间格式、预处理、常见失败排查）和 WPL 静态检查。
- 用户说“全量”时，按厂商补齐样本、依次 batch，并把输入与命中统计写到 `batch-hit-stats.md`。
- 对新增字段做脱敏检查，只约束新增字段，不回溯历史字段。

**适合谁**：要一次交付“解析加标准富化”的规则维护者。只做其中一端时，用 ingest 或 enrich。

## 安装

在本分支下执行，无需参数：

```
bash install-skill.sh
```

- 自动检测 `~/.claude/skills` 与 `~/.codex/skills`，两个都存在就都装；都不存在则装到 Claude。
- 只想装到某一个平台：加 `--claude` 或 `--codex`；装到自定义目录：加 `--dir <路径>`。
- 不在本地克隆、直接从 GitHub 安装时，脚本会自动取 `skill/standard` 分支，也可以用环境变量 `WP_SKILLS_REF` 指向别的分支或标签。

| 环境变量 | 作用 | 默认值 |
|----------|------|--------|
| `WP_SKILLS_REF` | 要安装的分支或标签 | `skill/standard` |
| `WP_SKILLS_SOURCE` | 来源仓库 | `wp-labs/wp-skills` |
| `WP_SKILLS_PLATFORM` | `codex`、`claude-code` 或 `auto` | `auto` |

## 同时装了多个时怎么办

正常只装一个。如果一个环境里装了多个 `wpl-oml-*`，而你提需求时没有点名用哪一个，skill 会先问你这次用哪个再继续；点名了就直接用。这是 skill 内置的约定，不是安装层的强制限制。

## 目录结构

```
skills/wpl-oml-standard/
├── SKILL.md      主说明：职责、流程、验证标准
├── skill.json    元数据与触发词
├── agents/       各平台的代理配置
└── references/   参考资料
├── scripts/      check_pipeline.py 等校验脚本
└── tests/        校验脚本的单元测试
```

## 维护

- 改名或增删文件时，同步更新 `SKILL.md` 的 `name`、`skill.json` 和 `agents/openai.yaml`。
- 四个分支各自独立演进；共用的 WPL/OML 语法资料如有修订，需要在各分支手动同步。
- 版本号记录在 `version.txt` 与 `skill.json`，变更记录见 [`CHANGELOG.md`](CHANGELOG.md)。

## 许可

MIT
