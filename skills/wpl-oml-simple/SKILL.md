---
name: wpl-oml-simple
description: 给定原始日志，写出 WPL 解析规则和简单的 OML 字段映射（不含地理位置、资产富化），并用 wpl-check 离线验证。适用于粘贴日志说「帮我解析」「帮我写规则」「这个日志怎么取字段」「规则匹配不上」。
triggers:
  - 提供日志样本要求解析
  - 编写或修改 WPL 规则
  - 编写或修改 OML 富化模型
  - 询问 WPL/OML 语法
  - 用 wpl-check 验证规则
  - 调试规则匹配失败
dependencies:
  optional:
    - wpl-check
    - wproj
  docs:
    - docs.warpparse.ai
    - editor.warpparse.ai
---

## 多个 skill 并存时

本仓库按分支提供四种互不相同的 skill，正常情况下一个环境只安装其中一个：

- `wpl-oml-standard`：一次完成 WPL 解析与 SDM2 标准 OML，含地理位置、资产富化
- `wpl-oml-ingest`：只做采集端：来源 WPL、平铺 OML、业务与原文双路、传输给富化端
- `wpl-oml-enrich`：只做富化端：接收平铺 JSON，做 log_type 路由与 SDM2 标准 OML 富化
- `wpl-oml-simple`：面向客户：简单 WPL 解析加简单 OML 映射，不含地理位置与资产富化（本 skill）

如果当前环境同时装了多个 `wpl-oml-*`，而用户没有点名使用哪一个，先问用户“这次用哪个 skill 生成规则”，得到答复后再继续；不要自行猜测。用户已经点名时直接使用被点名的 skill。

## 硬性边界：不许扫描用户的项目和目录

这是最高优先级的规则，任何步骤都不得违反：

- 只依据三样东西完成任务：用户给的原始日志、本 skill 自己的 `SKILL.md` 和 `references/`、测试目录 `~/wpl-oml/<日志来源简称>/`。
- **禁止的操作**：列出或搜索家目录、工作区根、`/Users`、`$HOME`、`~`、当前用户名目录（`pwd`/`ls`/`rg`/`find`/List/Explore）。禁止把读 SKILL 和搜索写在同一条命令里。禁止 `command -v`、`which`、`--help`。禁止写 `work-log.md`。
- 读完 SKILL 后直接写入 `~/wpl-oml/<来源>/` 三个文件。`wpl-check` 已存在，`syntax` 和 `sample` 分开跑。
- **若已经误扫：** 丢掉结果，不要道歉结束，立刻写三个文件继续。
- 除测试目录外，不创建、不修改任何其他位置的文件。写不出来只查本 skill 资料。

## 最短路径（目标 2 分钟内完成）

思考只做三步：看样本形态 → 套本文件写法 → 写文件并验证。不要复述资料，不要列目录，不要写工作记录。

1. 按下面形态速查写 WPL 和简单 OML，package/rule 用短来源名。
2. 只允许再读 1 个文件：`references/form-recipes.md`。其他 references 不要读。
3. 写入 `~/wpl-oml/<来源>/` 的 `sample.dat`、`parse.wpl`、`adm.oml`。两条检查分开跑，不要用 `&&`：
   - `wpl-check` **不认** `#[tag]` / `#[copy_event_parse]`。检查时去掉注解，交付文件仍可按本 skill 约定决定是否带注解。
   - `wpl-check syntax <去注解的wpl>`
   - `wpl-check sample --print <去注解的wpl> sample.dat`
4. 失败只改一处，最多 3 次。 第一次失败先对照 `references/form-recipes.md` 的分隔符、过滤边界、注解格式，不要自己猜转义。
   - **格式**：WPL、OML 必须多行缩进，每个字段一行，4 空格缩进，禁止压成一行。
   - 3 次仍失败：交付当前文件并写明卡在哪条报错，不要声称通过。
   - 打印数据类型、目录、完整 WPL、完整 OML、验证结果。
5. 工具预算：写文件 + 两次检查 + 至多 3 次修正。超过就停。

### 形态速查（细节见 `references/form-recipes.md`）

| 样本特征 | 形态 | WPL |
|---|---|---|
| `{` 开头 | 纯 JSON | `( json(...) )` |
| `k=v,k=v` | 逗号 KV | `( kvarr(...) )` |
| `k="v" k="v"` | 空格/引号 KV | `( kvarr(...)\s )` |
| `<n>` + RFC3339 + `k=v,` | Syslog + 逗号 KV | `_:pri<<,>>, time_3339, host, pid, kvarr(...)` |
| `<n>` + 模块 + 空格 KV | Syslog + 空格 KV | `_:pri<<,>>, chars:info\:, kvarr(...)\s` |
| `<n>` + `k=v\|k=v` | Syslog + 竖线 KV | `kvarr(...){\|(\S=)}` |
| `<n>` + 头 + `{` | Syslog + JSON | `_:pri<<,>>, N*_, symbol(标记), json(...)` |
| `<n>` + 类型词 + `[{` | Syslog + 类型 + JSON 数组 | `symbol(类型), (chars\[), json(...)` |
| 外层 JSON 含 `log` 字符串 | 容器包原文 | `json(...) \| take(log) \| json_unescape() \| (内层)` |
| `ip - - [时间] "GET` | 访问日志 | `ip:sip, 2*_, time:timestamp<[,]>, chars:request", ...` |
| 文本里是 `\"` | 转义引号 | 规则体第一行 `\|unquote/unescape\|` |

- 判别管道贴在 `json(...)` 或 `kvarr(...)` 后面，不要贴在整个 `(...)` 组后面。
- 被遮盖或含 `xxx` 的地址用 `chars` / `array/chars`，不要用 `ip`。
- 列表地址用 `array/chars`，不要用裸 `array`（会变成 `array/float`）。

## CLI 能力（已确认，禁止再探测）

本机默认已有 `wpl-check`（`/usr/local/bin/wpl-check`）。不要 `command -v`、`which`、`--help`。

| 场景 | 命令 | 不要做 |
|---|---|---|
| 本 skill | 只跑上面两条 `wpl-check` | 不要 `wpadm`、不要 `wparse batch`、不要 `wproj init` |
| 报 invalid keyword 且指向 `#` | 去掉注解再查 | 不要改 `--rule` / `--auto` 反复试 |

## 简单优先：一次写对，不做复杂操作

这个 skill 只做“简单解析 + 简单映射”，不是工程项目：

- 一次产出一份 WPL 和一份 OML：WPL 只取需要的字段，写得越短越好，能一条规则解决就不拆多条。
- OML 只做字段映射：`read` 取值、需要时转换时间、补几个固定头字段，**不做**地理位置、资产富化，不套多层对象、不拼接引用字段、不写临时中间变量。
- 不运行 `wparse batch`，不起工程，不写脚本，不装依赖，不做“再对比一下”的二次分析。
- 不确定的字段类型用 `chars`，不为了“更精确”去试各种类型。
- 验证只跑两条 `wpl-check`，失败就改一处重跑，最多 3 次。

# WPL 规则编写与验证

这个 skill 专注于一件事：**给定日志样本，产出正确的 WPL + OML 规则，并通过验证**。

## 职责边界

### 本 skill 处理

- 分析原始日志样本，识别格式类型
- 编写 WPL 解析规则（`parse.wpl`）
- 编写 OML 富化模型（`.oml`）
- 解释 WPL/OML 语法和语义
- 用 `wpl-check` 验证规则是否正确
- 调试规则匹配失败（字段缺失、类型错误等）
- 针对特定字段提取需求调整规则

### 本 skill 不处理

- WarpParse 是否适合当前场景的评估
- 工程目录初始化（`wproj init`）
- source/sink/connector 配置
- `wpgen` / `wp-monitor` 配置
- 生产部署和 rollout 策略
- 监控运维和故障排查

遇到以上内容，说明超出本 skill 范围，只回答与规则编写相关的部分。

## 工作方法

### 第一步：识别日志格式

收到样本后，先判断日志类型：

| 日志特征 | 对应 WPL 模式 |
|---------|-------------|
| 以 `{` 开头 | 纯 JSON：`json(...)` |
| `key=value` 或 `key: value` 对 | KV：`kvarr(...)` |
| 有 `\|` 分隔的固定字段 | CEF/固定分隔：多 group + `\|` |
| 以 `<数字>` 开头 | Syslog pri：`_:pri<<,>>` |
| Apache/Nginx CLF 格式 | `ip time/clf http/request http/status` |
| JSON 前有 syslog 前缀 | Syslog+JSON 复合 |
| BOM 头（`\xEF\xBB\xBF`） | 需加 `\| strip/bom \|` |

### 第二步：编写 WPL 规则

**精简原则（最重要）：WPL 只取后面真正要用的字段，其余一律跳过。**

- 不需要的字段用 `_` 跳过，连续多个用 `N*_`（如 `2*_` 跳过两个）。例如访问日志里恒为 `-` 的 ident、remote_user 和末尾的 x_forwarded_for，没有业务价值就跳过，不取名。
- 能整段取的就整段取，不要拆：请求行 `"GET / HTTP/1.1"` 取成一个 `chars:request"`，不拆方法、路径、版本；只有用户明确要分开时才拆。
- 字段名用短而通用的名字（`sip`、`timestamp`、`request`、`status`、`size`、`referer`），不加冗长前缀。
- 单规则时 package 名和 rule 名都用日志来源简称（如 `nginx`）。
- 默认**不写** `#[copy_raw]`、`#[tag]` 等注解；只有用户明确要求、或要在 OML 里读 `log_desc`、`log_type`、`raw_msg` 时才加。
- 结构只用一个 `( ... )` 分组，字段逐行写，行尾逗号，末尾可以带一个跳过项 `_,`。

**样本里没有、但这类日志可能出现的字段也要声明（JSON、KV）：**

- `json(...)` 里缺失的键不会让规则失败，缺的字段只是不输出；所以除了样本里有的字段，也要把这类日志的常见标准字段写进去，例如 `attack_ip`、`victim_ip`、`sport`、`dport`、`protocol`、`action`，以后数据带了就能直接取出来。
- 声明时按字段的实际含义选类型：IP 用 `ip`，端口、计数用 `digit`，拿不准或可能是 `-`、空串的用 `chars`。
- 文本定位日志（如 Nginx 访问日志）按位置取字段，没有这一说，不用补。

**规则结构模板（JSON 日志）：**

```wpl
package 业务简称 {
  rule 业务简称 {
    (
      json(
        chars@field1,
        ip@src_ip,
        digit@port,
      )
    )
  }
}
```

**访问日志（Nginx/Apache，CLF 风格）标准写法：**

```wpl
package nginx {
  rule nginx {
    (
      ip:sip,
      2*_,
      time:timestamp<[,]>,
      chars:request",
      digit:status,
      digit:size,
      chars:referer",
      http/agent",
      _,
    )
  }
}
```

- 时间用 `time:名<[,]>` 一次取出方括号里的内容；带引号的字段在字段名后加 `"`。**不要用 `symbol` 取引号或方括号**。
- User-Agent 是浏览器风格（Mozilla/… 开头）时用 `http/agent"`；是 `curl/…`、脚本、`-` 等非浏览器内容时改用 `chars:user_agent"`，因为 `http/agent` 会匹配失败。
- 只有原文引号是转义的 `\"` 时，规则体第一行加 `|unquote/unescape|`，最后一个带引号的字段不再写 `"`。不要用 `json()` 或 `chars_replace` 清洗普通文本行。
- `ident`、`remote_user`、`referer`、`x_forwarded_for` 的值常是 `-`，要取就用 `chars`，不能用 `ip`、`digit`、`time`。
- 一次写成，不要拆成多步清洗。

**语法要点：**
1. `json(...)` 必须包在 `(...)` 分组内
2. 日志末尾要取整行剩余文本时，最后一个字段写 `chars:名\0`；不带 `\0` 只会取到下一个分隔符之前
3. 类型拿不准时默认 `chars`；常用只有 `chars`、`digit`、`ip`、`time`/`time_timestamp`/`time/clf`、`array`。值可能是 `-` 或空时不要用 `ip`/`digit`/`time`，也不要用 `email`、`url`、`domain`（引擎不支持）
4. JSON 字段重命名：`chars@json_key:alias`，alias 是 OML 引用名
5. 有 type 字段区分类型时：`json(...) | f_chars_has(type_field, value)`

### 第三步：编写 OML 富化模型

**OML 格式：**

```oml
name : 业务简称
rule : 业务简称/业务简称
---
access_ip: ip = read(wp_src_ip);

client_ip: ip = read(sip);
status: digit = read(status);
```

- **没有数据的字段也要写映射**：凡是 WPL 里声明了的字段（包括样本里没出现的，如 `attack_ip`、`victim_ip`），OML 都要写对应的 `read`。这类日志的标准端点字段也一样，例如源/目的 IP 和端口，即使当前样本没有也写上。
- 直接写 `字段 = read(名);` 即可：字段不存在时 `read` 返回 ignore，该字段不输出；以后数据带了这个字段就会自动输出。**不要**加默认值（`{ _ : chars() }`）或 `skip_empty`，否则没数据时会输出占位值。
- IP、端口字段保留类型标注，如 `attack_ip: ip = read(attack_ip);`、`dport: digit = read(dport);`。
- `name` 与 WPL 的 rule 名一致，`rule` 是 `package名/rule名`。
- 不读 WPL 里用 `_` 跳过的位置字段；WPL 里取了名或声明了的字段都要映射。
- 只有 WPL 里加了 `#[tag]`、`#[copy_raw]` 注解时，才在头部追加 `log_desc = read(log_desc);`、`log_type = read(log_type);`、`raw_msg = pipe take(raw_msg) | json_escape;`。

**语法要点：**
1. 每行结尾必须有 `;`
2. `raw_msg` 用 `take`（只能用一次），其他字段用 `read`
3. 时间字段：`read(field) | Time::to_ts_zone(8, ms)`
4. Unix 秒级时间戳字段用 `time_timestamp@field` 类型
5. **空行规则**：头部字段后加一个空行，业务字段之间**不加任何空行**

### 第四步：在固定目录自测，并把结果打印出来

**目标是又快又对：只做下面这些，不要读无关文件，不要跑 `wparse batch`，不要做额外探索。**

1. 在用户目录下建测试目录 `~/wpl-oml/<日志来源简称>/`，写入三个文件：
   - `sample.dat`：用户给的原始日志原文，一字不改（已有多条就放多条）；
   - `parse.wpl`：WPL 规则；
   - `adm.oml`：OML 映射。
2. 在该目录里只跑两条验证：

```bash
wpl-check syntax parse.wpl
wpl-check sample parse.wpl sample.dat
```

3. 失败就按报错修一处、重跑；最多重试 3 次。仍失败时如实说明卡在哪一步，不要输出未验证的规则。
4. 通过后在回复里**原样打印**文件里的内容，并写明测试目录路径，按下面“输出格式”给出。

## 常见陷阱

### WPL 陷阱

```wpl
# ❌ 错误：JSON 内不写过滤
json(chars@type, ...) | f_chars_has(type, login)   # ✅ 正确：先解析再过滤

# ❌ 错误：遗漏字段命名
ip\s digit\s chars\0    # ip/digit/chars 没有命名，OML 无法引用
# ✅ 正确
ip:src_ip\s digit:port\s chars:message\0

# ❌ 错误：http/agent 匹配非浏览器 UA
http/agent:ua           # 非浏览器 UA 会失败
# ✅ 正确
chars:ua                # 统一用 chars

# ❌ 错误：分隔符错误方向
chars,digit             # 逗号在 chars 后面，但应该写 chars\,
# ✅ 正确
chars\,digit            # 分隔符写在前一个字段后面（\, 表示逗号分隔）
```

### OML 陷阱

```oml
# ❌ 错误：遗漏分号
field1 = read(x)
field2 = read(y)   # 缺分号会报错

# ✅ 正确
field1 = read(x);
field2 = read(y);

# ❌ 错误：rule 路径不匹配 WPL
name : my_rule
rule : /mypackage/rule_name   # 必须匹配 WPL 的 package/rule

# ❌ 错误：直接读取不存在的字段
field = read(nonexistent);   # 字段不存在时返回 ignore，下游会 ignore 传播
# ✅ 正确：提供默认值
field = read(nonexistent) { _ : chars() };
```

## 输出格式

最终回复只包含这几项，内容必须与测试目录里的文件完全一致：

1. 数据类型：一句话说明是什么日志。
2. 测试目录：`~/wpl-oml/<日志来源简称>/`。
3. WPL 规则：`parse.wpl` 的完整内容（代码块）。
4. OML 规则：`adm.oml` 的完整内容（代码块）。
5. 验证结果：两条 `wpl-check` 的结果各一行。

不输出字段解析表、建议或延伸说明。

## 参考文档索引

- `references/form-recipes.md` — 形态速查（JSON、KV、syslog 组合、容器包原文、访问日志）
