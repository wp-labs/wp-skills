# wp-skills（分支：skill/ingest）

本分支只提供一个 skill：**`wpl-oml-ingest`** —— 采集端 WPL 与平铺 OML。

仓库按分支拆成四种互不相同的规则 skill。每个分支只带自己的那一个，安装哪个由你检出哪个分支决定，安装脚本不需要任何“装哪个”的参数。

## 四个 skill 一览

| 分支 | skill | 负责什么 | 是否做地理位置/资产富化 |
|------|-------|----------|--------------------------|
| `skill/standard` | `wpl-oml-standard` | 一次完成 WPL 解析和 SDM2 标准 OML，并做完整验证 | 做 |
| `skill/ingest` | `wpl-oml-ingest` | 只做采集端：来源 WPL、平铺 OML、业务与原文双路、传给富化端 | 不做 |
| `skill/enrich` | `wpl-oml-enrich` | 只做富化端：接收平铺 JSON，做路由和 SDM2 标准 OML 富化 | 做 |
| `skill/simple` | `wpl-oml-simple` | 面向客户：根据原始日志写简单 WPL 和简单 OML 映射 | 不做 |

`ingest` 与 `enrich` 是同一条链路的上下游：前者负责把原始日志解析并平铺，后者承接它的输出再做标准化和富化。`standard` 则是把两段合在一起的单仓完整版。

## 当前分支：wpl-oml-ingest

**负责做什么**：采集端。接收原始 UDP、TCP、Kafka 等日志，把来源字段提取出来、平铺成统一 JSON，并保证下游能拿到业务与原文两路。

**它做了什么**
- 编写来源 WPL，提取全部可确认的来源字段，字段保持原名和原值，不为下游目标模型做类型转换。
- 编写平铺 OML：只做简单映射和链路字段注入（`event_id`、`dev_ip`、`tenant_id`、`log_type`、`log_desc` 和原规则标签），不含地理位置、资产或任何知识库查询。
- 保证非 ignore 日志同时产生业务消息和原文消息，两路使用同一个 `event_id`，并经 TCP JSON line 发送给富化端。
- 约定 package、rule、`log_type` 的命名与 `ignore` 过滤方式，约束 OML 字段顺序。
- 样本与验证：维护每个 package 的样本并汇总成批量输入，逐规则统计命中，核对 ingest→enrich 两路条数与 `event_id`。
- 内置 WPL 实测手册和新增字段脱敏检查。

**适合谁**：负责接入新日志来源的人。字段富化和标准化不在这里做。

## 安装

在本分支下执行，无需参数：

```
bash install-skill.sh
```

- 自动检测 `~/.claude/skills` 与 `~/.codex/skills`，两个都存在就都装；都不存在则装到 Claude。
- 只想装到某一个平台：加 `--claude` 或 `--codex`；装到自定义目录：加 `--dir <路径>`。
- 不在本地克隆、直接从 GitHub 安装时，脚本会自动取 `skill/ingest` 分支，也可以用环境变量 `WP_SKILLS_REF` 指向别的分支或标签。

| 环境变量 | 作用 | 默认值 |
|----------|------|--------|
| `WP_SKILLS_REF` | 要安装的分支或标签 | `skill/ingest` |
| `WP_SKILLS_SOURCE` | 来源仓库 | `wp-labs/wp-skills` |
| `WP_SKILLS_PLATFORM` | `codex`、`claude-code` 或 `auto` | `auto` |

## 同时装了多个时怎么办

正常只装一个。如果一个环境里装了多个 `wpl-oml-*`，而你提需求时没有点名用哪一个，skill 会先问你这次用哪个再继续；点名了就直接用。这是 skill 内置的约定，不是安装层的强制限制。

## 目录结构

```
skills/wpl-oml-ingest/
├── SKILL.md      主说明：职责、流程、验证标准
├── skill.json    元数据与触发词
├── agents/       各平台的代理配置
└── references/   参考资料
├── scripts/      check_pipeline.py 等脚本
└── tests/        脚本单元测试
```

## 维护

- 改名或增删文件时，同步更新 `SKILL.md` 的 `name`、`skill.json` 和 `agents/openai.yaml`。
- 四个分支各自独立演进；共用的 WPL/OML 语法资料如有修订，需要在各分支手动同步。
- 版本号记录在 `version.txt` 与 `skill.json`，变更记录见 [`CHANGELOG.md`](CHANGELOG.md)。

## 许可

MIT
