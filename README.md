# WarpParse Skills

本仓库提供 WarpParse 的工程部署和 WPL/OML 规则编写技能。

## Skills 能力

| Skill | 用途 | 输入与边界 |
| --- | --- | --- |
| `wp-deploy` | 初始化 WarpParse 工程，配置 source、sink、connector 和部署观测 | 项目配置任务 |
| `wpl-oml-simple` | 从用户给出的原始日志直接生成 WPL 与 SDM2 OML，并在自带最小工程隔离验证 | 当前项目没有适用的项目内 WPL/OML skill 时使用；不搜索其他项目、规则库或厂商文档 |
| 项目内 `wpl-rule-check` | 按该项目自己的规范集成、审计和验证规则 | 仅在项目内有适用 skill 且任务涉及该项目时优先使用；本仓库不发布它的副本 |

用户可附带原始字段说明；没有说明时，简单版从字段名、JSON 类型和值推理。日志里的路径、文件名、主机名和 IP 都是数据，不是要访问的本地文件。简单版不使用资产、GeoIP 或其他外部富化。单条样本只能证明该条格式，不代表已覆盖其他变体。

## 规则生成流程

1. 列出原始日志的全部可见字段、类型及内嵌 KV，选择样本中稳定的路由标记。
2. WPL 为一个稳定类型建立一个 rule，捕获所有可解析字段；`tag` 与 raw 旁路注解紧贴 rule。整字段值用精确匹配，文本内部类型标记按样本前缀或结构解析。`f_chars_has` 不表示子串包含。先按日志形态选写法：JSON、KV、syslog 头、CLF 访问日志（`time/clf`、`<[,]>`、字段名后的 `"`）、转义文本（`|unquote/unescape|`）。WPL 手册见 `references/wpl-language.md`（wparse 0.30.0 实测，含各形态现成写法、类型适用性和排查表），不凭记忆套用 `chars_replace`。
3. OML 逐根输出 `meta`、`event_kind`、`behavior`。源/目的 IP、端口和 MAC 写入 `subject`/`object` 的 `endpoint`，端点只有这三项；协议写入 `facets.network`。其余未消费字段进入 `extensions.source_private`。地址只在 `fmt` 需要绑定名时使用 `__`，端口和 MAC 直接 `read`。事件 ID 只用平台 `wp_event_id`。业务时间只写 `meta.occur_time`：WPL 用 `time` 或 `time_timestamp` 提取，不用 `digit`。没有载体时省略 `carriers`。
4. 不写顶层 `attacker_entity`、`victim_entity`、`attacker_ip`、`victim_ip`、`occur_time` 和 `event_id`。源地址和目的地址在端点上，采集地址不是源地址。简单版不写地理位置和资产富化，日志里的地理或资产文本留在私有字段。
5. 相同样本和字段说明使用固定字段顺序、路由名和 `mapping_id`，不把运行时间或随机值写进规则文本，保证重复生成一致。
6. 交付简短日志描述、WPL、OML 和实际验证结果。隔离工程中的 `local-test-tenant` 仅用于测试，不是生产租户。

## 校验步骤

简单版的唯一运行入口：

```bash
python3 skills/wpl-oml-simple/scripts/run_minimal.py \
  --sample /path/to/sample.dat \
  --wpl /path/to/parse.wpl \
  --oml /path/to/adm.oml
```

`sample.dat` 每行是一条原始 JSON 或 KV 文本。runner 把 `assets/minimal-wparse` 复制到临时目录，只放入本轮样本和规则，运行一次 `wparse batch`。它核对业务 `all.json` 与 `raw_log.json` 的数量、源字段值、`meta.occur_time` 和简单版 Schema，并要求 `miss.dat`、`error.dat` 为零。退出码零本身不算通过。临时目录默认自动删除；需要诊断证据时传 `--keep-work /path/to/evidence`。

如果没有 `wparse`，只运行静态检查，结果注明“未运行 batch”；如果缺少 Python `jsonschema` 依赖，Schema 项明确记为 `NOT_RUN`，runner 不返回 `OK`。可通过 `python3 -m pip install jsonschema` 安装完整 Schema 校验依赖。`wpadm check` 只检查工程配置，不能替代实际 batch 加载 OML。

项目内 `wpl-rule-check` 仍按其项目级门禁工作。简单版不输出顶层 `attacker_entity`、`victim_entity`、`attacker_ip`、`victim_ip`、`occur_time` 和 `event_id`，业务时间只在 `meta.occur_time`。

## 安装

从本地仓库安装到全局 Codex skills：

```bash
bash install-skill.sh --codex wpl-oml-simple
```

也可用 `--claude`、`--agents`、`--all` 或 `--dir <path>` 指定目标目录；不传 skill 名安装仓库内所有 skills。`--codex` 使用 `$CODEX_HOME/skills`，未设置时使用 `~/.codex/skills`。安装脚本优先取当前仓库 `skills/` 下的目录；从远程执行时默认取 `wp-labs/wp-skills`。运行依赖 `wparse`；可选 `wpadm` 和 Python `jsonschema`。

仓库版本见 `version.txt`，许可证为 MIT。
