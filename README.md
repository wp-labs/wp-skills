# wp-skills（分支：skill/enrich）

本分支只提供一个 skill：**`wpl-oml-enrich`** —— 富化端 WPL 路由与标准 OML。

仓库按分支拆成四种互不相同的规则 skill。每个分支只带自己的那一个，安装哪个由你检出哪个分支决定，安装脚本不需要任何“装哪个”的参数。

## 四个 skill 一览

| 分支 | skill | 负责什么 | 是否做地理位置/资产富化 |
|------|-------|----------|--------------------------|
| `skill/standard` | `wpl-oml-standard` | 一次完成 WPL 解析和 SDM2 标准 OML，并做完整验证 | 做 |
| `skill/ingest` | `wpl-oml-ingest` | 只做采集端：来源 WPL、平铺 OML、业务与原文双路、传给富化端 | 不做 |
| `skill/enrich` | `wpl-oml-enrich` | 只做富化端：接收平铺 JSON，做路由和 SDM2 标准 OML 富化 | 做 |
| `skill/simple` | `wpl-oml-simple` | 面向客户：根据原始日志写简单 WPL 和简单 OML 映射 | 不做 |

`ingest` 与 `enrich` 是同一条链路的上下游：前者负责把原始日志解析并平铺，后者承接它的输出再做标准化和富化。`standard` 则是把两段合在一起的单仓完整版。

## 当前分支：wpl-oml-enrich

**负责做什么**：富化端。承接采集端发来的平铺 JSON，按 `log_type` 路由，生成 SDM2 标准 OML，并完成地理位置、LDM2、资产等富化。

**它做了什么**
- 编写 WPL 路由：用 `json()` 直接取采集端已提供的字段，按 `log_type` 路由，一条规则可接收多个传输值。
- 编写 SDM2 标准 OML：生成目标业务事件，完成 GeoIP、LDM2、资产富化；没有字段或知识库证据时说明缺口，不伪造富化值。
- 保证 `event_id` 从采集端一路传到业务事件和原文事件，不重新生成；原文按 `raw_log` 路由并保留原值，不增加转义层。
- 约束时间转换、资产并列命中的排序、WPL 与 OML 的命名对齐。
- 验证：用采集端输出联调，核对业务与原文条数、`event_id`、原文无额外转义，并与原项目输出按稳定键逐字段对比。

**适合谁**：负责标准化与富化的人。原始协议解析和字段采集由 ingest 负责。

## 安装

在本分支下执行，无需参数：

```
bash install-skill.sh
```

- 自动检测 `~/.claude/skills` 与 `~/.codex/skills`，两个都存在就都装；都不存在则装到 Claude。
- 只想装到某一个平台：加 `--claude` 或 `--codex`；装到自定义目录：加 `--dir <路径>`。
- 不在本地克隆、直接从 GitHub 安装时，脚本会自动取 `skill/enrich` 分支，也可以用环境变量 `WP_SKILLS_REF` 指向别的分支或标签。

| 环境变量 | 作用 | 默认值 |
|----------|------|--------|
| `WP_SKILLS_REF` | 要安装的分支或标签 | `skill/enrich` |
| `WP_SKILLS_SOURCE` | 来源仓库 | `wp-labs/wp-skills` |
| `WP_SKILLS_PLATFORM` | `codex`、`claude-code` 或 `auto` | `auto` |

## 同时装了多个时怎么办

正常只装一个。如果一个环境里装了多个 `wpl-oml-*`，而你提需求时没有点名用哪一个，skill 会先问你这次用哪个再继续；点名了就直接用。这是 skill 内置的约定，不是安装层的强制限制。

## 目录结构

```
skills/wpl-oml-enrich/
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
