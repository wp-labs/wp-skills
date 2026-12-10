# WPL/OML 实作速查（新标准）

## WPL

```wpl
#[tag(log_desc: "产品事件", log_type: "event_log")]
package vendor {
  rule event_log {
    (json(time@event_time, ip@src_ip, ip@dst_ip, chars@action))
  }
}
```

- `chars`：文本；`digit`：整数；`time`/`time_timestamp`：时间；`ip`：地址；`array`：数组。
- 业务 JSON 必须逐个展开字段：`json(chars@name, digit@code, ...)`。禁止业务规则用 `json()` 空参数整包接收。`ignore` 规则允许 `json()`。
- JSON/KV 中只提取源文档实际定义的字段。明确的时间、IP、端口和数组必须使用对应类型。源日志自己的类型键不要捕获成 `log_type`，那个名字留给规则 tag。
- 一种格式一个稳定 rule；路由规则见下一节「WPL 规则判别规范」。
- `@name` 是字段捕获名，OML 只能读取已捕获字段。字段遗漏先修 WPL，不在 OML 中读取不存在的字段。
- 每个业务 rule 保留独立 raw 旁路：`copy_event_parse(rule: "raw_log/raw_log")`；不修改明确的 ignore 规则。

### WPL 规则判别规范

目标：任意一条日志只命中一条 rule；判别条件短、稳定、可读；样本多一个空格、少一个引号也不改变命中。函数语义以官网为准（[管道函数](https://docs.warpparse.ai/beta/zh/10-user/03-wpl/03-wpl_pipe_functions.html)）。

**1. 判别和取值分离。** 判别只放在 rule 末尾的管道里；字段提取只负责取值，提取失败不应成为区分规则的手段。禁止靠「某个字段能不能被拆出来」「某个 `symbol` 级联能不能走通」来区分日志类型。

**2. 判别只允许这几种，按优先级选：**

| 优先级 | 写法 | 用于 | 注意 |
| --- | --- | --- | --- |
| 1 | `f_chars_has(类型字段, 值)` | 文档定义了稳定的类型/事件字段（JSON/KV 解析后） | 精确等于；数字型类型码也按字符串比，写 `f_chars_has(logtype, 16)` |
| 2 | `f_chars_in(类型字段, [..])` | 一条 rule 接一组值；或整组 `ignore` | 列表内值必须来自文档，不得为了命中补值 |
| 3 | `symbol(字面量)` / `peek_symbol(字面量)` | 无结构化字段的 syslog/文本，类型词在固定槽位 | 括号内整体精确匹配，`=` 不是运算符；括号内不加前导空格；`peek_symbol` 不消费 |
| 4 | `f_chars_not_has` / `f_has` | 仅用于「同一类型下的补集」或「同一业务两种字段形态」 | 缺失字段时 `f_chars_not_has` 也成功；必须有同包兄弟规则作为对照 |

`chars:` 字面量、`_:pri<<,>>`、`2*_`、分隔符只负责对齐格式，不是判别条件。

**3. 单一判别键。** 同包 rule 尽量用同一个类型字段（全包只看 `cls_event_type`，或全包只看 `recorder`）。需要两个字段才唯一（`recorder` + `type`）时，文档里必须有明确依据才可叠加。

**4. 互斥。** 同包任意两条 rule 的判别集合不得有交集；有包含关系时窄的写前面，并在注释里写明顺序依赖（例如腾讯云 VPC 先 `f_chars_has(version, 0001_0002)` 再 `f_chars_in(version, [0001_0001, 0001_0002])`）。`f_chars_not_has` 兜底 rule 必须放在被排除的所有 rule 之后。每条 rule 配至少一条正样本。

**5. 不使用的手段。** `starts_with`（对不上不失败，只改成 `ignore`）、`regex_match`（脆、难审计）、依赖字段能否提取成功来分流、依赖 `chars_replace` 把原文修成可解析形态再判别。源格式必须预清洗才能解析时，清洗只在解析阶段，不得同时承担判别。

**6. 无结构化类型字段的文本日志（auditd、syslog 键值串）。** 先找结构化类型字段；没有时才用 `symbol`/`peek_symbol`，且每条 rule 只用一处类型字面量（如 `peek_symbol(type=SYSCALL)`），其余字段统一用 key=value 拆分取值。不要对每个 `key=` 单独写 `chars:xxx_kv | take(xxx_kv) | (symbol(key=), digit:...)` 级联：每个都引入「顺序、空格、缺字段即不命中」的风险，且不提供任何判别信息。

**7. 反例。** `models/wpl/host/parse.wpl` 的 `host_audit_syscall`/`execve`/`path`/`cwd` 把判别（`symbol(type=SYSCALL)`）和字段拆分（二十多个 `symbol(key=)` 与 `chars_replace`）混在一起，字段缺失、顺序变化或带 `0x1D` 就整条不命中，兜底的 `host_audit` 还靠 `f_chars_not_has` 反向排除。它是历史写法，不是模板；新写或重构按第 1～6 条处理。

### WPL 引擎已知陷阱（写错会让规则静默不命中）

- `symbol(...)` 括号内不能带前导空格：`symbol( msg=audit)` 会失效；吃单个冒号写 `symbol(:)`，禁止 `symbol():`。
- `chars:X` 只取到下一个分隔符；整行剩余文本必须写 `chars:X\0`（实测可用，不会让规则失效）。
- 完整、已实测的 WPL 手册（类型、时间格式、`<[,]>`、结尾 `"`、`|unquote/unescape|` 等预处理、kvarr 分隔符、占位符 `-`、容器 JSON 配方、不支持的写法）见 [`wpl-language.md`](wpl-language.md)；写任何 WPL 前先读它。
- 规则“看起来解析了”不等于命中：必须用 debug parse 或 batch 的 `miss.dat`/兜底规则命中情况确认每条样本命中了预期 rule。

## OML 引擎约束

- 没有 `null` 字面量：`x = null;`、`object { a = null; }` 都会让 `load oml model` 报 `oml code parse fail`。未知就不写该键。禁止 `is_empty() => read(null)`，也禁止再用一层 `match` 去读这个结果。`read(null)` 不是字段，读不到内容。可选对象直接 `read` 已经算好的值。
- `match` 分支结果只接受 `read/take`、值字面量、`collect`、静态符号；`fmt(...)`、`calc(...)`、管道表达式先绑定到 `__` 字段再在分支里 `read(...)`。`object { ... }` 成员同样不接受顶层表达式。
- `fmt` 必须使用命名占位符并显式绑定：`fmt("endpoint::{__sip}", @__sip)`；`fmt("x::{}", @a)` 会得到空 `ref_id`。
- `match` 不能嵌套 `match`；多级回退先拆成多个 `__` 临时变量再逐级 `match`。
- 对缺失字段 `match read(field) { is_empty() => ... }` 会让整个赋值无输出；需要保证有值的兼容字段，用 `read(option:[field, <已定义的哨兵变量>])` 兜底，并在报告里说明。
- 富化查询无命中时，嵌套的 `geo/system/organization` 可能被输出成空对象 `{}`；门禁会拒绝空对象，输出前确保这些对象只在有值时生成。
- 引擎不输出空数组：`carriers = array {};` 等于没写，没有载体时直接省略 `carriers`。
- 多 rule 头：首条跟在 `rule :` 同行，其余缩进成行；禁止 `rule :` 单独成行，也禁止逗号同行（会报 need '---' separation line）。

## OML 固定结构

```oml
name : <log_type>
rule : <package>/<rule>
---
__now = Now::time();
// 1. 归一化、结果和对象身份临时值
// 2. 业务时间 -> Time::to_ts_zone(8, ms)
// 3. 四类 IP 富化
// 4. meta / behavior / subject / object / carriers / observation / extensions
```

业务 `name` 只写规则名，不带包名前缀。`ignore` 的 `name` 保留 `<package>/ignore`，否则各厂商无法区分。`rule` 必须带 `<package>/<rule>` 前缀。

### 常用表达式

```oml
__ip: ip = read(src_ip);
__name = pipe read(file_path) | path(name);
__action = match read(action) {
    chars(block) => chars(block);
    chars(allow) => chars(allow);
    _ => chars(unknown);
};
__occur_time = pipe read(event_time) | Time::to_ts_zone(8, ms);
```

标准对象、富化和方向计算只在需要变换时写入唯一 `__` 临时变量（`pipe`、`fmt`、`match`、`select`、类型标注、需复用的同一次取时），再复用它；`__x = read(x)` 这类同名纯转手删除定义、消费处直接 `read(x)`。下面四个顶层兼容字段直接读取 WPL 捕获的原始字段，不读取带 `ip` 类型的临时变量。普通字段直接 `read`，只有契约要求省略空值且有明确条件时才使用 `skip_empty`。

### meta 固定写法

这几项直接写在 `meta` 里，不先定义 `__` 再读回来。

```oml
mapping_id = chars(<package>.<log_type>.behavior.v2);
data_source = object {
    vendor = chars(<厂商>);
    product = chars(<产品>);
    category = chars(<auth|network|audit|system|alert>);
    instance_id = read(__device_ip);
};
source_record = object {
    log_id = read(option:[<源记录标识>, wp_event_id]);
    log_type = read(log_type);
    log_name = read(log_desc);
    record_kind = chars(activity);
};
```

- `mapping_id` 版本固定 `v2`。`<package>` 和 `<log_type>` 与 WPL 的 package、该 rule 的 tag `log_type` 一致。
- `data_source.product` 与 `vendor` 一样直接 `chars(...)`。不要 `__product = chars(...); product = read(__product);`。
- `log_type` 读引擎从 tag 注入的 `log_type`，固定 `log_type = read(log_type);`。
- `log_id`：记录标识的源字段名按文档和样本确定，不限定叫 `log_id`。能确定就 `read(option:[该字段, wp_event_id])`。看不出来或源日志没有记录标识时写 `read(wp_event_id)`。修改已有规则时，不确定就不改原赋值。

### 新行为信封投影

- `meta`：身份、时间、映射版本和 `data_source`。
- `behavior`：`layer/type/operation/outcome/message`；`outcome` 必须由来源动作/结果证据推导。
- `subject/object`：实体角色；实体未知时省略整个键，不可用空对象。
- `carriers`：承载进程/脚本的引用数组，没有关系证据就省略整个键；不得用主体/客体冒充载体。
- `facets`：领域行为细节；只使用 Schema 登记的 `network/process/file/authentication/http` 等领域键。
- `observation`：检测产品的 observer、动作、assertion 和 evidence refs。
- `extensions`：只保留无法标准化的私有字段、画像、富化和未知非空值。

兼容顶层保留 `attacker_entity`、`victim_entity`、`attacker_ip`、`victim_ip`、`occur_time`，但不输出顶层 `event_id`。检测事件中的攻击者和受害者使用标准对象及 `observation.assertion.attacker[]`、`observation.assertion.victim[]`。

前四个字段始终输出。逐条检查 WPL 捕获和 `__sip/__dip/__attacker_ip/__victim_ip` 的原始读取来源，再按本条日志实际可用的字段选择：`attacker_entity` 为攻击者 IP、攻击者 host、源 IP、源 host、空字符串；`victim_entity` 为受害者 IP、受害者 host、目的 IP、目的 host、空字符串；`attacker_ip` 为攻击者 IP、源 IP、空字符串；`victim_ip` 为受害者 IP、目的 IP、空字符串。来源字段名因产品而异，不固定写成 `src_ip/dest_ip`。每级使用 `match read(原始字段) { is_empty() => 下一级或 chars(""); _ => read(原始字段); }`，保证空字符串兜底；不要从已转换的 `__` IP 值回填这四个兼容字段。

### 四类 IP 富化

只对原始字段语义明确的通信或攻防 IP 查询 GeoIP。GeoIP 的 IP 数字化统一先 `intranet_replace`（按 `[intranet_nets]` 判断内网并换成固定 IP，避免错误富化为外网地理位置），GeoIP 必须如此；资产查询（变量名含 `asset`）禁止 `intranet_replace`：

```oml
__sip_ip_num = pipe @__sip | intranet_replace("202.106.0.0") | ip_to_biguint;
```

查询结果仍是 `__` 临时值。`geo`、`system`、`organization` 写在对应 `endpoint`/`host` 里面，不要抽成 `__obj_*`/`__opt_*`，也不要 `skip_empty`：

```oml
geo = object {
    country_code = read(__attacker_country_code);
    country = read(__attacker_country_name);
    province = read(__attacker_province_name);
    city = read(__attacker_city_name);
    continent_name = read(__attacker_continent_name);
    latitude = read(__attacker_latitude);
    longitude = read(__attacker_longitude);
};
system = object {
    id = read(__attacker_system_id);
    name = read(__attacker_system_name);
};
organization = object {
    name = read(__attacker_company_name);
};
```

官网当前没有 `endpoint.resource`，资产编号、名称、类型分别写入 `endpoint.asset_id`、`endpoint.asset_name`、`endpoint.asset_type`，其余资产结果按语义平铺到 `endpoint.system.{id,name}` 或 `endpoint.organization.{id,name}`。`endpoint.asset_id` 不参与 `ref_id`，`asset_name` 不等同于 `host.name`，`asset_type` 按需归一到 `device.type` 或 `resource.kind`。四类 IP 及其 GeoIP/资产不得复用到 carriers。通信方向写 `facets.network.direction`，攻击方向写 `observation.assertion.attack_direction`。

### 来源告警

告警标题、严重度、规则、处置动作和检测结论进入 `observation.assertion`。来源 action 保留原文；`behavior.outcome` 按文档或样本里的结果/动作映射生成（拒绝/阻断 → `denied`），不能因“告警日志”而写死。看不出结果时用 `unknown`，不要询问。不能只用产品名、标题或 severity 代替结果。

- OML 语句行尾不得带 `//` 注释：引擎会把它并入下一条语句，报 `invalid symbol / expected need '='`；注释必须独占一行。
- 缩进按大括号层级，每深一层 4 个空格。同一对象的成员必须同一缩进；`};` 与打开该对象的语句对齐。不要把后插入的字段多缩进一层，也不要让收尾的 `};` 掉到上一层。
- `meta.tenant_id` 直接写 `chars(2092453428448002048)`，不定义 `__tenant_id`。
