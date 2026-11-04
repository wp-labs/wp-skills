# WarpZTNA（零信任网关）源字段归档

> 2026-10-23 建立。依据：145 生产 miss.dat 提取的 10 条真实报文（`models/wpl/warp_ztna/sample.dat`）。
> 产品：dayu warp-ztna（零信任网关，AppFace `warp-ztna-audit`）；接入：syslog RFC5424 UDP → 145:31600（规划 31610），源 `10.158.0.10`。
> 官方字段文档暂缺（`NEEDS_INPUT`：设备侧字段枚举以实际报文为准，新增枚举时更新本文件）。

## 报文结构

```text
<134>1 <RFC3339 UTC> - warp-ztna-audit - <msgid=activity_code> [warp@32473 k="v" ...] <摘要文本> {JSON body}
```

- RFC5424 头：PRI VERSION TIMESTAMP HOSTNAME(`-`) APP-NAME(`warp-ztna-audit`) PROCID(`-`) MSGID(=activity_code) SD([warp@32473 …]) MSG
- SD-PARAMS 固定企业号 `warp@32473`，含 `event_id` / `activity_code` / `initiator_id` / `target_id`（与 JSON body 重复，WPL 不捕获）
- **判别必须两道**：T4 `APP-NAME` 归属产品（`f_chars_has(app_name, warp-ztna-audit)`）+ T6 `MSGID` 归属事件类型（`peek_symbol`）。
  31600 是 SafeLine / 通用 syslog 共用口；实测只锚 MSGID 时，把 APP-NAME 换成其他产品名仍会命中，
  会被误标成 dayu 零信任事件。
- MSG = 摘要文本（词数随事件类型 2/3/4 不等）+ JSON body

## JSON body 字段（全部为顶层平铺，`meta` 为嵌套对象）

| 字段 | 类型 | 语义 | 实测样例 |
|---|---|---|---|
| `activity` | string | 事件摘要（人类可读，等于摘要文本） | `Policy deleted` / `User logged in peer` |
| `activity_code` | string | 事件类型枚举（点分小写） | `policy.delete` / `group.delete` / `user.peer.login` / `peer.login.expire` / `warp-ztna-audit.test`(仅测试报文，无 body) |
| `event_id` | string | 事件序号（设备侧自增） | `"1537"` |
| `event_timestamp` | string | RFC3339 UTC，与 RFC5424 头时间一致 | `2026-10-23T05:49:52.766229Z` |
| `initiator_email` | string | 发起者邮箱（服务账号为空串） | `zhangyu@dy-sec.com` / `""` |
| `initiator_id` | string | 发起者 ID（人=Base64 GUID；服务账号=UUID） | `CiRmZDFm…` / `75d28a1a-5aa3-…` |
| `initiator_name` | string | 发起者显示名 | `张钰` / `svc-warp-ztna-orch` |
| `meta.name` | string | 目标对象名（策略名/组名/终端名） | `warp-ztna-pol-jit-AR-20261023-002-tcp.22.30000.32767-…` / `yudeMac-mini-2.local` |
| `meta.reason` | string | 仅 peer 事件：原因 | `session expiration` |
| `meta.ip` | string | 仅 peer 事件：终端 overlay IP（写入 `object.device.ip`） | `100.74.10.69` |
| `meta.fqdn` | string | 仅 peer 事件：终端 FQDN | `yudeMac-mini-2.netbird.selfhosted` |
| `meta.ipv6` | string | 仅 peer 事件：终端 IPv6 | `fd96:b0cc:…` |
| `meta.location_connection_ip` | string | 仅 peer 事件：**连接来源公网/出口 IP**（与 overlay IP 语义不同） | `220.181.41.82` |
| `meta.location_country_code` / `meta.location_city_name` | string | 仅 peer 事件：连接来源地理（本次样本为空串） | `""` |
| `meta.created_at` | string | 仅 peer 事件：终端注册时间（RFC3339 UTC） | `2026-10-21T08:22:05.8571…Z` |
| `meta.location_geo_name_id` | string | 仅 peer 事件：GeoNameId（当前 WPL 未捕获） | `0` |
| `target_id` | string | 目标对象 ID（策略/组/终端） | `dbdbp90cqb7s739qempg` |

## activity_code 枚举与行为映射（实测 23 种，2026-10-23）

按仓内同类复合模型（`dm_terminal_log`、`jhpt_api_access_log`）的既有做法：**一个 log_type + OML 内 `match` 动态分派**，
未登记的取值走 `_ =>` 兜底而不是落 miss。

- WPL：按**摘要词数**分 3 条规则（2/3/4 词），与 code 无关；判别只用 `f_chars_has(app_name, warp-ztna-audit)`。
- OML：单文件、3 个 rule 目标，`match(activity_code)` 分派 category/type/operation/outcome。
- 新增 code：词数在 2..4 内则 **WPL 零改动**，只需在 OML 的表里加一行。
- 未登记 code：仍入库，`operation=unknown`、`outcome=unknown`、`type=change`（兜底），
  原始 code 从 `extensions.source_private.msgid` 可查 → 用它（或
  `WHERE behavior_outcome='unknown'`）发现后再补映射。

| activity_code | 词数 | category | type | operation | outcome |
|---|---|---|---|---|---|
| `policy.add` | 2 | audit | appear | policy_add | success |
| `group.add` | 2 | audit | appear | group_add | success |
| `network.create` | 2 | audit | appear | network_create | success |
| `network.resource.create` | 3 | audit | appear | network_resource_create | success |
| `network.router.create` | 3 | audit | appear | network_router_create | success |
| `peer.setupkey.add` | 2 | audit | appear | peer_setupkey_add | success |
| `policy.delete` | 2 | audit | disappear | policy_delete | success |
| `group.delete` | 2 | audit | disappear | group_delete | success |
| `network.resource.delete` | 3 | audit | disappear | network_resource_delete | success |
| `network.router.delete` | 3 | audit | disappear | network_router_delete | success |
| `user.peer.delete` | 2 | audit | disappear | user_peer_delete | success |
| `network.update` | 2 | audit | change | network_update | success |
| `network.router.update` | 3 | audit | change | network_router_update | success |
| `peer.group.add` | 4 | audit | change | peer_group_add | success |
| `peer.user.add` | 2 | audit | change | peer_user_add | success |
| `resource.group.add` | 4 | audit | change | resource_group_add | success |
| `user.group.add` | 4 | audit | change | user_group_add | success |
| `user.join` | 2 | audit | change | user_join | success |
| `user.approve` | 2 | audit | change | user_approve | success |
| `user.unblock` | 2 | audit | change | user_unblock | success |
| `user.peer.login` | 4 | auth | read | user_peer_login | allowed |
| `peer.login.expire` | 3 | auth | disappear | peer_session_expire | observed |
| `warp-ztna-audit.test` | 4 | — | —（无 JSON body，`json()` 失败） | — | 落 miss（连通性自测） |

判定依据：

- `appear`：策略/组/网络/终端密钥等**实体创建**；`disappear`：同一族实体的**删除/会话终结**；
  `change`：既有实体被更新，或组归属/成员关系变化（`*.group.add`、`peer.user.add`、`user.join/approve/unblock`）。
- `user.peer.login` 用 `read`：认证是原地判定，数据不跨边界（官方判据 `login→read`）。
- `success` 用于执行段（activity 为过去式，编排器已完成）；`allowed` 仅用于认证处置段；
  `observed` 用于会话过期这类只记录事实的场景。
- **未列入本表的 code 仍会入库**：`operation=unknown`/`outcome=unknown`，原始 code 见
  `extensions.source_private.msgid`。这样厂商新增动作不会静默丢失，也不会污染 miss。

## 引擎实测约束（0.31.1-E4，2026-10-23 探针）

| 探针 | 结果 | 结论 |
|---|---|---|
| `f_chars_has(app_name, warp-ztna-audit)`（app_name 为原始 token 字段） | 12/12 命中 | 原始 token 字段可用 |
| `f_chars_has(activity_code, policy.add)`（activity_code 来自 `json()`） | 0 命中 | **对 json() 捕获字段失效** |
| `f_chars_in(activity_code, [policy.add, group.add])` | 0 命中 | 同上，不能做白名单 |
| `chars_replace(".", "_")` 后 `f_chars_in(code_canon, [policy_add, ...])` | 0 命中 | 替换有效但过滤仍失效 |
| `peek_symbol(policy.add)`（原始 token） | 按预期命中 | 结构化文本判别可用 |
| `chars:summary{*({)}`（跳过摘要到 `{` 的 preserve 模式） | 语法不接受 | 无法用 1 条规则覆盖不同词数，故 3 条 |

因此：**产品判别用 `f_chars_has(app_name, …)`；事件类型判别不在 WPL 做，全部交给 OML 的
`match(activity_code)`**——这也与仓内 `dm_terminal_log` / `jhpt_api_access_log` 的分工一致。

## 实体口径

- subject = 发起者：`account`（ref_id=`account::<initiator_id>`，name/email）
- object：策略/组 → `resource`（ref_id=`resource::<target_id>`，name=meta.name）；终端 → `device`（ref_id=`device::<target_id>`，name=meta.name，ip=meta.ip）
- 观察者：`application::warp_ztna`
- PII 注意：initiator_name/email 为同事真实姓名邮箱，**对外导出（DAYU-SDM）必须脱敏**（sync-opensource PII 门禁覆盖）。

## 判别与回归证据（2026-10-23）

| 用例 | 期望 | 实测 |
|---|---|---|
| 4 条规则各自正样本 | 命中 | 4/4 命中（`wpl-check sample --expr`） |
| APP-NAME 换成 `another-product` | 拒绝 | 4/4 拒绝 |
| MSGID 换成其他 event | 拒绝 | 4/4 拒绝 |
| 145 引擎 0.31.1-E4 batch（23 条真实样本 + 1 条未登记 code） | 全部命中 | w2=13 / w3=6 / w4=4，共 23 信封 + 23 raw，1 条 miss（自测报文，预期） |
| 未登记 code（`policy.rename`） | 入库且标记 unknown | `operation=unknown`、`outcome=unknown`、`msgid=policy.rename` 可查 |
| SDK schema / behavior / Doris 投影 | 0 错误 | 0 错误（剥离引擎注入的 `wp_oml_name` 后） |
| `event_id` 与 raw 旁路对应 | 多重集一致 | 一致 |
| schema / behavior / Doris 投影 | 0 错误 | 0 错误（剥离引擎注入的 `wp_oml_name`） |

⚠️ 本地 0.22.5 / 0.27.1 引擎与生产语义不同代，`wpl-check` 只用于快速回归，权威结论以 0.31.1-E4 为准。
⚠️ `sdm2_log.raw_log.occur_time` 与行为表 `occur_time` 的一致性属**仓库级既有问题**：
共享的 `raw_log/raw_log` OML 用 `Now::time()`（接入时间），而业务 OML 按规范用来源时间；
实测 `tencent_cwp` 同样 62/62 不一致，不是本包引入，需单独评估。
