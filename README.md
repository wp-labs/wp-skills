# wp-skills（分支：skill/simple）

本分支只提供一个 skill：**`wpl-oml-simple`** —— WPL 解析与简单 OML（客户版）。

仓库按分支拆成四种互不相同的规则 skill。每个分支只带自己的那一个，安装哪个由你检出哪个分支决定，安装脚本不需要任何“装哪个”的参数。

## 四个 skill 一览

| 分支 | skill | 负责什么 | 是否做地理位置/资产富化 |
|------|-------|----------|--------------------------|
| `skill/standard` | `wpl-oml-standard` | 一次完成 WPL 解析和 SDM2 标准 OML，并做完整验证 | 做 |
| `skill/ingest` | `wpl-oml-ingest` | 只做采集端：来源 WPL、平铺 OML、业务与原文双路、传给富化端 | 不做 |
| `skill/enrich` | `wpl-oml-enrich` | 只做富化端：接收平铺 JSON，做路由和 SDM2 标准 OML 富化 | 做 |
| `skill/simple` | `wpl-oml-simple` | 面向客户：根据原始日志写简单 WPL 和简单 OML 映射 | 不做 |

`ingest` 与 `enrich` 是同一条链路的上下游：前者负责把原始日志解析并平铺，后者承接它的输出再做标准化和富化。`standard` 则是把两段合在一起的单仓完整版。

## 当前分支：wpl-oml-simple

**负责做什么**：面向使用我们产品的客户。你给一条原始日志，它直接写出 WPL 解析规则和简单的 OML 字段映射，并验证通过后再交付，你不需要了解 OML 的复杂逻辑。

**它做了什么**
- 先判断日志形态（JSON、键值对、Syslog、访问日志、竖线分隔、带 BOM 等），再选对应的 WPL 写法。
- 生成 `parse.wpl` 和简单的 OML：只做字段映射，不含地理位置、资产富化。
- 用 `wpl-check` 做语法检查和样本匹配测试，两步都通过才交付；不会把验证命令留给你自己去跑。
- 输出保持简洁：只给“数据类型、WPL 规则、OML 规则”三项。
- 内置常见陷阱清单，帮助排查规则匹配失败。

**适合谁**：只想把一类日志解析清楚、取出字段的客户。需要标准富化或完整链路，请使用其他三个 skill 之一。

## 安装

在本分支下执行，无需参数：

```
bash install-skill.sh
```

- 自动检测 `~/.claude/skills` 与 `~/.codex/skills`，两个都存在就都装；都不存在则装到 Claude。
- 只想装到某一个平台：加 `--claude` 或 `--codex`；装到自定义目录：加 `--dir <路径>`。
- 不在本地克隆、直接从 GitHub 安装时，脚本会自动取 `skill/simple` 分支，也可以用环境变量 `WP_SKILLS_REF` 指向别的分支或标签。

| 环境变量 | 作用 | 默认值 |
|----------|------|--------|
| `WP_SKILLS_REF` | 要安装的分支或标签 | `skill/simple` |
| `WP_SKILLS_SOURCE` | 来源仓库 | `wp-labs/wp-skills` |
| `WP_SKILLS_PLATFORM` | `codex`、`claude-code` 或 `auto` | `auto` |

## 同时装了多个时怎么办

正常只装一个。如果一个环境里装了多个 `wpl-oml-*`，而你提需求时没有点名用哪一个，skill 会先问你这次用哪个再继续；点名了就直接用。这是 skill 内置的约定，不是安装层的强制限制。

## 目录结构

```
skills/wpl-oml-simple/
├── SKILL.md      主说明：职责、流程、验证标准
├── skill.json    元数据与触发词
├── agents/       各平台的代理配置
└── references/   参考资料
```

## 维护

- 改名或增删文件时，同步更新 `SKILL.md` 的 `name`、`skill.json` 和 `agents/openai.yaml`。
- 四个分支各自独立演进；共用的 WPL/OML 语法资料如有修订，需要在各分支手动同步。
- 版本号记录在 `version.txt` 与 `skill.json`，变更记录见 [`CHANGELOG.md`](CHANGELOG.md)。

## 许可

MIT
