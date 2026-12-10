# 运行日志标准目录（log_record v2.0）

来源：[Dayu-SDM 运行日志标准](https://sdm.docs.dy-sec.com/pages/runtime-standard.html#mode-ref)，按 2026-12-04 官网页面内嵌机器目录 `RT_DATA` 与 `log-record.md` 同步。本文件是运行日志 OML 建模基线，**不是** SDM 行为信封。

`runtime_log.log_record`（v2.0）是运行日志域的**统一单表**（24 列）。此前预览的 `app_log` / `infra_log` 双表已合并回本表；禁止再写成两张独立表，也禁止把运行日志塞进 `sdm_event_behavior`。

| 表 | 中文名 | 主键 | 契约版本 |
|---|---|---|---|
| `runtime_log.log_record` | 统一运行日志 | `DUPLICATE KEY(tenant_id, occur_time, raw_id)` | `schema_version = "2.0"` |

Kafka 物理消息里 `occur_time` / `ingest_time` 是 **13 位 unix 毫秒正整数**（`>= 1000000000000`）；Routine Load 转成 Doris `DATETIME(3)` UTC。`raw_id` 是追踪 ID，不是去重键，也不是 SDM `event_id`。

平台自身 `tenant_id` 固定 `dayu-sec`（禁止空白）。这与行为信封里的数字租户常量不是同一域，不要互相套用。

权威 JSON Schema：`references/contracts/log-record.schema.json`。DDL / Routine Load：`010_log_record.sql`、`011_routine_load_log_record.sql`。OML 骨架：`references/templates/oml-log-record-skeleton.oml`。运行日志 **不要** 套 `meta` / `event_kind` / `behavior` / `subject` / `object`。

## 分流

| 样本 | `log_domain` | 不要写到 |
|---|---|---|
| 租户/业务应用（容器或非容器） | `business` | `sdm_event_behavior` |
| 平台自身服务 | `platform` | `sdm_event_behavior` |
| 数据库、缓存、MQ、网关（含 Nginx/APISIX 访问与错误）、搜索、存储、注册中心 | `infra`（必填 `component_category` + `component_type`） | `sdm_event_behavior` |
| 尚未专项规则的统一收集 | `generic` | — |
| 安全检测、合规行为、WAF/IDS | `sdm_event_behavior` + `raw_log` | `log_record` |
| 高危 DDL / 数据库鉴权失败（同时有运维与安全价值） | 允许一源双出：`log_record`（`infra`）+ `sdm_event_behavior`，同一 `raw_id` | 不要复制成两套不同追踪 ID |

`log_domain = infra` 时 `component_category`、`component_type` 必填；非 `infra` 时这两列不写（Kafka 可 `null`，OML 则省略键）。

`extra` 约束：必须是纯嵌套 JSON 对象；禁止顶层点号字面量键；禁止重复已有标量列；禁止再存一份 `body`。槽位按条件输出：`extra.k8s` 只在 `deploy_mode = k8s` 时写，`extra.docker` 只在 `docker` 时写，`extra.http` 只在 `component_category = gateway` 时写；不适用的槽位省略该键。槽位内成员缺失时直接省略该成员，空对象 `{}` 允许保留。

---

## 物理列（22 标量 + `body` + `extra`）

必填：`tenant_id`、`occur_time`、`raw_id`、`schema_version`、`log_domain`、`deploy_mode`、`source_type`。

| # | 列名 | 物理类型 | 必填 | 索引 | 说明 |
|---|---|---|---|---|---|
| 1 | `tenant_id` | VARCHAR(128) | 是 | Key | 租户 ID；平台自身固定 `dayu-sec`，禁止空白 |
| 2 | `occur_time` | DATETIME(3) | 是 | Key | 发生时间 UTC，分区键；Kafka 传 unix 毫秒 |
| 3 | `raw_id` | VARCHAR(128) | 是 | Key | 追踪 ID，非去重键，非 SDM `event_id` |
| 4 | `seq` | BIGINT | 否 | — | 同毫秒保序键（Agent 单调序号或文件偏移） |
| 5 | `ingest_time` | DATETIME(3) | 否 | — | 采集端进入平台时间 UTC，OML 写 `read(now)`（A 侧 `Now::time()` 输出）；Kafka 缺省时 RL 以 `NOW(3)` 补齐。不要用本端 `Now::time()`，那是 `parse_time` |
| 6 | `schema_version` | VARCHAR(32) | 是 | — | 现行唯一值 `2.0` |
| 7 | `log_domain` | VARCHAR(32) | 是 | 倒排 | `business` / `platform` / `infra` / `generic` |
| 8 | `component_category` | VARCHAR(32) | 仅 infra | 倒排 | `database` / `cache` / `mq` / `gateway` / `search` / `storage` / `registry` / `other` |
| 9 | `component_type` | VARCHAR(64) | 仅 infra | 倒排 | 标准小写名：`mysql` / `postgresql` / `doris` / `redis` / `kafka` / `nginx` / `apisix` 等 |
| 10 | `deploy_mode` | VARCHAR(32) | 是 | 倒排 | `k8s` / `docker` / `host` / `serverless` / `cloud_managed` / `unknown` |
| 11 | `source_type` | VARCHAR(32) | 是 | — | `container_stdout` / `file` / `systemd` / `cloud_api` / `syslog` / `tcp` / `http` / `otlp` |
| 12 | `log_source` | VARCHAR(255) | 否 | Bloom | 采集源标识（文件路径 / systemd unit / 统一收集 tag） |
| 13 | `env` | VARCHAR(32) | 否 | 倒排 | `prod` / `staging` / `test` / `dev` |
| 14 | `cluster_name` | VARCHAR(255) | 否 | 倒排 | 基础设施所在集群或资源池名 |
| 15 | `namespace` | VARCHAR(255) | 否 | 倒排 | 逻辑分组或 K8s namespace |
| 16 | `service_name` | VARCHAR(255) | 否 | Bloom | 逻辑服务/应用/组件对外名；禁止 `unknown`，无法确认则省略 |
| 17 | `service_version` | VARCHAR(64) | 否 | 倒排 | 应用版本号或容器镜像 tag |
| 18 | `instance_id` | VARCHAR(255) | 否 | Bloom | 部署无关实例唯一标识（前后文追溯锚点） |
| 19 | `host_name` | VARCHAR(255) | 否 | — | 宿主机/节点名 |
| 20 | `host_ip` | VARCHAR(64) | 否 | — | 宿主机/节点 IP |
| 21 | `severity` | VARCHAR(16) | 否 | 倒排 | `trace` / `debug` / `info` / `warn` / `error` / `fatal`；无法识别则省略，禁止用 stdout/stderr 猜测 |
| 22 | `trace_id` | VARCHAR(128) | 否 | Bloom | W3C `trace_id`，缺失时回落 `request_id` / `correlation_id` |
| 23 | `body` | STRING | 否 | NGRAM_BF | 唯一正文（多行堆栈已拼接，单条上限 1 MiB） |
| 24 | `extra` | VARIANT | 否 | — | 嵌套口袋，见下 |

`instance_id` 查询固定 `WHERE tenant_id=? AND instance_id=? ORDER BY occur_time, seq, raw_id`。样例口径：K8s 可用 Pod 名；host 文件可用 `<host_name>:<service_name>[:instance]`。

---

## 枚举

### `log_domain`

| 值 | 含义 |
|---|---|
| `business` | 租户/业务应用 |
| `platform` | 平台自身应用 |
| `infra` | 基础软件组件（必填 `component_category` 与 `component_type`） |
| `generic` | 统一收集、尚未细分 |

### `component_category`（仅 infra）

| 值 | 典型 `component_type` |
|---|---|
| `database` | `mysql`、`postgresql`、`doris`、`oracle`、`mongodb`、`clickhouse`、`foundationdb` |
| `cache` | `redis`、`memcached`、`valkey` |
| `mq` | `kafka`、`rabbitmq`、`rocketmq`、`pulsar` |
| `gateway` | `nginx`、`apisix`、`envoy`、`kong`、`haproxy` |
| `search` | `elasticsearch`、`opensearch` |
| `storage` | `minio`、`ceph`、`hdfs`、`victorialogs`、`victoriametrics` |
| `registry` | `nacos`、`etcd`、`zookeeper`、`apollo` |
| `other` | — |

### `deploy_mode` / `source_type` / `severity`

- `deploy_mode`：`k8s` / `docker` / `host` / `serverless` / `cloud_managed` / `unknown`
- `source_type`：`container_stdout` / `file` / `systemd` / `cloud_api` / `syslog` / `tcp` / `http` / `otlp`（与 `deploy_mode` 正交）
- `severity`：`trace` / `debug` / `info` / `warn` / `error` / `fatal`

---

## `extra` 槽位

| 槽位 | 场景 | 键 |
|---|---|---|
| `extra.k8s` | `deploy_mode = k8s` | `pod_name`、`pod_uid`、`container_name`、`container_id`、`container_image`、`pod_ip` |
| `extra.docker` | `deploy_mode = docker` | `container_name`、`container_id`、`container_image` |
| `extra.log` | 通用 | `iostream`（stdout/stderr，不用于猜 severity）、`file.name`、`logger`、`thread`、`truncated` |
| `extra.source` | 采集端来源元数据（全 domain 通用） | `family`、`log_type`、`source_time` |
| `extra.process` | `deploy_mode = host` | `pid`、`executable`、`systemd_unit` |
| `extra.trace` | 微服务/Web | `span_id`、`request_id` |
| `extra.business` | `log_domain = business` | `entity_id`、`entity_type`、`stage`、`status`、`error_code` |
| `extra.http` | `component_category = gateway` | `method`、`path`（已去 query）、`status`、`bytes`、`client_ip`、`protocol`、`host`、`request_time`、`upstream`、`upstream_status`、`upstream_response_time`、`referer`、`user_agent`、`x_forwarded_for` |
| `extra.db` | `component_category = database` | `log_kind`（`server_error` / `query_error` / `slow` / `runtime` / `ddl`）、`database`、`table`、`user`、`client_ip`、`sqlstate`、`duration_ms`、`lock_time_ms`、`rows_examined`、`rows_sent` |
| `extra.mq` | `component_category = mq` | `topic`、`partition`、`offset`、`consumer_group`、`broker_id` |
| `extra.cache` | `component_category = cache` | `db_index`、`key_prefix`、`command`、`duration_ms` |

网关 HTTP 细节留在 `extra.http.*`，不要再升成独立标量列。数据库慢查询/报错性质写在 `extra.db.log_kind`，不要另造顶层 `log_kind`。

`extra.source` 只放标量列装不下的采集端来源信息：采集族 `family`（如 `ApplicationLog`）、A 侧路由类型 `log_type`、应用自写的 `source_time`（与信封 `ts` 可能不同）。`unit` 已进 `log_source`、`agent` 已进 `instance_id`，不在此重复。
