# 运行日志标准目录（app_log / infra_log）

来源：[Dayu-SDM 运行日志标准](https://sdm.docs.dy-sec.com/pages/runtime-standard.html#mode-ref)，按 2026-12-02 官网页面内嵌机器目录 `RT_DATA` 与 `log-record` 设计原文同步。本文件是运行日志 OML 建模基线，**不是** SDM 行为信封。

旧表 `log_record` 已废止：原强绑定 K8s、混装应用与组件的一张表，拆成 `runtime_log.app_log`（v2.0）与 `runtime_log.infra_log`（v1.0）。禁止再写 `log_record` 或把运行日志塞进 `sdm_event_behavior`。

| 表 | 中文名 | Topic | 主键 | 契约版本 |
|---|---|---|---|---|
| `runtime_log.app_log` | 应用日志 | `runtime_app_log` | `DUPLICATE KEY(tenant_id, occur_time, raw_id)` | `schema_version = "2.0"` |
| `runtime_log.infra_log` | 基础组件日志 | `runtime_infra_log` | `DUPLICATE KEY(tenant_id, occur_time, raw_id)` | `schema_version = "1.0"` |

Kafka 物理消息里 `occur_time` / `ingest_time` 是 **13 位 unix 毫秒正整数**（`>= 1000000000000`）；Routine Load 转成 Doris `DATETIME(3)` UTC。`raw_id` 是追踪 ID，不是去重键，也不是 SDM `event_id`。

平台自身 `tenant_id` 固定 `dayu-sec`（禁止空白）。这与行为信封里的数字租户常量不是同一域，不要互相套用。

两表共享 18 列公共底座口径：`tenant_id`、`occur_time`、`raw_id`、`ingest_time`、`schema_version`、`deploy_mode`、`source_type`、`env`、`cluster_name`、`namespace`、`service_name`、`instance_id`、`host_name`、`host_ip`、`severity`、`trace_id`、`body`、`extra`。`cluster_name` 一律指基础设施集群/资源池；`service_name` 一律指逻辑服务/站点/组件集群名，禁止填 `unknown`。

权威 JSON Schema：`references/contracts/app-log.schema.json`、`references/contracts/infra-log.schema.json`。DDL / Routine Load：`020_app_log.sql`、`021_routine_load_app_log.sql`、`030_infra_log.sql`、`031_routine_load_infra_log.sql`。

## 分流（先选表，再填列）

| 样本 | 目标表 | 不要写到 |
|---|---|---|
| 容器/非容器业务或平台应用日志、统一收集通用文本 | `app_log` | `infra_log`、`sdm_event_behavior` |
| 数据库、缓存、MQ、网关（含 Nginx 全量访问与错误）、搜索、存储、注册中心 | `infra_log` | `app_log` |
| 自研业务/平台网关的**代码**日志（如 wist-gateway 应用日志） | `app_log` | `infra_log` |
| 安全检测、合规行为、WAF/IDS、账号爆破 | `sdm_event_behavior` + `raw_log` | 运行日志表 |
| 宿主机常规 OS 噪音（systemd/syslog 心跳） | 默认不采 | — |
| 高危 DDL / 数据库鉴权失败（同时有运维与安全价值） | 允许一源双出：`infra_log` + `sdm_event_behavior`，同一 `raw_id` | 不要复制成两套不同追踪 ID |

`extra` 约束：必须是纯嵌套 JSON 对象；禁止顶层点号字面量键（如 `{"k8s.pod_name":"x"}`）；禁止重复已有标量列；禁止再存一份 `body`。某扩展键成为高频过滤条件后再升标量列。

OML 骨架：`references/templates/oml-app-log-skeleton.oml`、`references/templates/oml-infra-log-skeleton.oml`。运行日志 **不要** 套 `meta` / `event_kind` / `behavior` / `subject` / `object`。

---

## `app_log` 物理列（21 标量 + `extra`）

必填：`tenant_id`、`occur_time`、`raw_id`、`schema_version`、`log_domain`、`deploy_mode`、`source_type`。

| # | 列名 | 物理类型 | 必填 | 索引 | 说明 |
|---|---|---|---|---|---|
| 1 | `tenant_id` | VARCHAR(128) | 是 | Key | 租户 ID；平台自身固定 `dayu-sec`，禁止空白 |
| 2 | `occur_time` | DATETIME(3) | 是 | Key | 日志发生时间 UTC，分区键；Kafka 传 unix 毫秒 |
| 3 | `raw_id` | VARCHAR(128) | 是 | Key | 追踪 ID，非去重键，非 SDM `event_id` |
| 4 | `seq` | BIGINT | 否 | — | 同毫秒保序键（Agent 单调序号或文件偏移） |
| 5 | `ingest_time` | DATETIME(3) | 否 | — | 进入平台时间 UTC；Kafka 缺省时 RL 以 `NOW(3)` 补齐 |
| 6 | `schema_version` | VARCHAR(32) | 是 | — | 契约版本，现行唯一值 `2.0` |
| 7 | `log_domain` | VARCHAR(32) | 是 | 倒排 | `business` / `platform` / `generic` |
| 8 | `deploy_mode` | VARCHAR(32) | 是 | 倒排 | `k8s` / `docker` / `host` / `serverless` / `unknown` |
| 9 | `source_type` | VARCHAR(32) | 是 | — | `container_stdout` / `file` / `systemd` / `syslog` / `tcp` / `http` / `otlp` |
| 10 | `log_source` | VARCHAR(255) | 否 | Bloom | 采集源标识（日志文件路径 / systemd unit / 统一收集 tag） |
| 11 | `env` | VARCHAR(32) | 否 | 倒排 | `prod` / `staging` / `test` / `dev` |
| 12 | `cluster_name` | VARCHAR(255) | 否 | 倒排 | 基础设施所在集群或资源池名 |
| 13 | `namespace` | VARCHAR(255) | 否 | 倒排 | 逻辑分组或 K8s namespace |
| 14 | `service_name` | VARCHAR(255) | 否 | Bloom | 逻辑服务/应用名；禁止写入 `unknown` |
| 15 | `service_version` | VARCHAR(64) | 否 | 倒排 | 应用版本号或容器镜像 tag |
| 16 | `instance_id` | VARCHAR(255) | 否 | Bloom | 部署无关实例唯一标识（前后文追溯锚点） |
| 17 | `host_name` | VARCHAR(255) | 否 | — | 宿主机/节点名 |
| 18 | `host_ip` | VARCHAR(64) | 否 | — | 宿主机/节点 IP |
| 19 | `severity` | VARCHAR(16) | 否 | 倒排 | `trace` / `debug` / `info` / `warn` / `error` / `fatal`；无法识别则省略，禁止用 stdout/stderr 猜测 |
| 20 | `trace_id` | VARCHAR(128) | 否 | Bloom | W3C `trace_id`，缺失时回落 `request_id` / `correlation_id` |
| 21 | `body` | STRING | 否 | NGRAM_BF | 唯一正文（多行堆栈已拼接，单条上限 1 MiB） |
| 22 | `extra` | VARIANT | 否 | — | 嵌套口袋：`k8s` / `docker` / `log` / `process` / `trace` / `business` |

### `instance_id` 构成

查询固定 `WHERE tenant_id=? AND instance_id=? ORDER BY occur_time, seq, raw_id`。

| `deploy_mode` | `source_type` | `instance_id` | 示例 |
|---|---|---|---|
| `k8s` | `container_stdout` / `file` | `<pod_name>/<container_name>`（单容器可简写 `<pod_name>`） | `order-api-7bbfd9f988-7fvtv/order-api` |
| `docker` | `container_stdout` | `<host_name>/<container_name>` | `ent-gw-01/wist-center-stack-web` |
| `host` | `file` | `<host_name>:<service_name>[:instance]` | `prod-app-07:order-service:8082` |
| `host` | `systemd` | `<host_name>:<systemd_unit>` | `prod-app-07:billing-worker.service` |
| `unknown` | `tcp` / `syslog` / `http` | `<host_name_or_ip>:<log_source>` | `192.0.2.29:legacy-erp` |

### `app_log.extra` 槽位

| 槽位 | 场景 | 键 |
|---|---|---|
| `extra.k8s` | `deploy_mode = k8s` | `pod_name`、`pod_uid`、`container_name`、`container_id`、`container_image`、`pod_ip` |
| `extra.docker` | `deploy_mode = docker` | `container_name`、`container_id`、`container_image` |
| `extra.log` | 通用 | `iostream`（stdout/stderr，不用于猜 severity）、`logger`、`thread`、`truncated`、`original_length` |
| `extra.process` | `deploy_mode = host` | `pid`、`executable`、`systemd_unit` |
| `extra.trace` | 微服务/Web | `span_id`、`request_id` |
| `extra.business` | `log_domain = business` | `entity_id`、`entity_type`、`stage`、`status`、`error_code` |

`log_domain`：`business` 租户/业务应用；`platform` 平台自身服务；`generic` 尚未专项规则的统一收集。

---

## `infra_log` 物理列（28 标量 + `extra`）

必填：`tenant_id`、`occur_time`、`raw_id`、`schema_version`、`component_category`、`component_type`、`deploy_mode`、`source_type`、`log_kind`。

| # | 列名 | 物理类型 | 必填 | 索引 | 说明 |
|---|---|---|---|---|---|
| 1 | `tenant_id` | VARCHAR(128) | 是 | Key | 租户 ID；平台自身固定 `dayu-sec` |
| 2 | `occur_time` | DATETIME(3) | 是 | Key | 发生时间 UTC；Kafka 传 unix 毫秒 |
| 3 | `raw_id` | VARCHAR(128) | 是 | Key | 追踪 ID；双出行为表时用同一值关联 |
| 4 | `ingest_time` | DATETIME(3) | 否 | — | 入平台时间 UTC |
| 5 | `schema_version` | VARCHAR(32) | 是 | — | 现行唯一值 `1.0` |
| 6 | `component_category` | VARCHAR(32) | 是 | 倒排 | `database` / `cache` / `mq` / `gateway` / `search` / `storage` / `registry` / `other` |
| 7 | `component_type` | VARCHAR(64) | 是 | 倒排 | 标准小写名：`mysql` / `postgresql` / `doris` / `redis` / `kafka` / `nginx` / `apisix` 等 |
| 8 | `component_role` | VARCHAR(32) | 否 | 倒排 | `fe` / `be` / `primary` / `replica` / `master` / `data` / `broker` / `controller` / `sentinel` / `gateway` / `operator` |
| 9 | `deploy_mode` | VARCHAR(32) | 是 | 倒排 | `k8s` / `docker` / `host` / `cloud_managed` / `unknown`（无 `serverless`） |
| 10 | `source_type` | VARCHAR(32) | 是 | — | `container_stdout` / `file` / `cloud_api` / `syslog` / `tcp` / `otlp`（无 `systemd`/`http`） |
| 11 | `env` | VARCHAR(32) | 否 | 倒排 | 与 `app_log` 同口径 |
| 12 | `cluster_name` | VARCHAR(255) | 否 | 倒排 | 与 `app_log` 同口径 |
| 13 | `namespace` | VARCHAR(255) | 否 | 倒排 | 逻辑命名空间或 K8s namespace |
| 14 | `service_name` | VARCHAR(255) | 否 | Bloom | 组件对外逻辑服务/站点/集群名 |
| 15 | `instance_id` | VARCHAR(255) | 否 | Bloom | 组件实例标识（如 `pg-ha-cluster-0`、`192.0.2.15:3306`、RDS 实例 ID） |
| 16 | `host_name` | VARCHAR(255) | 否 | — | 宿主机/节点名（云托管可空） |
| 17 | `host_ip` | VARCHAR(64) | 否 | — | 宿主机/实例接入 IP |
| 18 | `log_kind` | VARCHAR(32) | 是 | 倒排 | `server_error` / `query_error` / `access` / `slow` / `runtime` / `ddl` / `audit` / `other` |
| 19 | `severity` | VARCHAR(16) | 否 | 倒排 | 与 `app_log` 同闭集 |
| 20 | `error_type` | VARCHAR(64) | 否 | 倒排 | 跨组件归一异常（开放扩展，推荐见下） |
| 21 | `status_code` | VARCHAR(64) | 否 | 倒排 | 原始错误码 / SQLSTATE / HTTP 状态码 |
| 22 | `operation` | VARCHAR(64) | 否 | 倒排 | 操作/命令（`SELECT` / `CREATE TABLE` / `KEYS` / `PRODUCE` / `GET` / `POST`） |
| 23 | `target_resource` | VARCHAR(255) | 否 | Bloom | 目标对象，口径见下表 |
| 24 | `duration_ms` | DOUBLE | 否 | — | 操作或请求耗时（毫秒） |
| 25 | `client_ip` | VARCHAR(64) | 否 | Bloom | 调用方 IP |
| 26 | `actor` | VARCHAR(128) | 否 | Bloom | 调用身份（DB 账号 / MQ Consumer Group / Redis ACL 用户） |
| 27 | `trace_id` | VARCHAR(128) | 否 | Bloom | 与 `app_log.trace_id` 联查；缺失 W3C 时回落 `request_id` |
| 28 | `body` | STRING | 否 | NGRAM_BF | 原始正文 / 慢 SQL / 报错详情（单条上限 1 MiB） |
| 29 | `extra` | VARIANT | 否 | — | `db` / `mq` / `cache` / `http` / `runtime` |

`log_kind`：`server_error` 组件自身故障；`query_error` 调用方查询/操作失败；`access` 网关全量访问（2xx–5xx 都落此项，用 `status_code` 过滤）；`slow` 慢查询/慢命令；`runtime` 常规状态变更；`ddl` 结构变更；`audit` 非安全检测类运维审计；`other` 暂未归类。

`status_code` 是 VARCHAR。统计 HTTP 状态段禁止字符串字典序（如 `>= '400'`），用 `log_kind = 'access' AND status_code LIKE '4__'` 或 `CAST(status_code AS INT)`。

### `target_resource`

| `component_category` | 填什么 | 示例 |
|---|---|---|
| `database` | 库名或 `库.表` | `order_db`、`sdm2_log.raw_log` |
| `cache` | Key 前缀（无则 `db:<index>`） | `user:session:*`、`db:0` |
| `mq` | Topic / Queue | `runtime_app_log` |
| `gateway` | 已去 query 的 path（upstream 放 `extra.http.upstream`） | `/api/v1/orders` |
| `search` | Index | `logs-2026.11` |
| `storage` | Bucket | `dayu-backups` |

### `infra_log.extra` 槽位

| 槽位 | 场景 | 键 |
|---|---|---|
| `extra.db` | `database` | `database`、`table`、`user`、`application_name`、`backend_type`、`sqlstate`、`lock_time_ms`、`rows_examined`、`rows_sent` |
| `extra.http` | `gateway` | `protocol`、`time_local`、`bytes`、`referer`、`user_agent`、`x_forwarded_for`、`upstream`、`upstream_status`、`upstream_latency_ms` |
| `extra.mq` | `mq` | `topic`、`partition`、`offset`、`consumer_group`、`broker_id` |
| `extra.cache` | `cache` | `db_index`、`key_prefix`、`command` |
| `extra.runtime` | 通用 | `k8s.*`、`docker.*`、`cloud.*`（region/provider/instance_arn）、`log.file.name`、`log.iostream` |

### 原 `log_record` Nginx `extra.http.*` 迁移

| 原路径 | 新落点 |
|---|---|
| `extra.http.client_ip` | 标量 `client_ip` |
| `extra.http.method` | 标量 `operation` |
| `extra.http.path` | 标量 `target_resource`（已去 query） |
| `extra.http.status` | 标量 `status_code`；`log_kind = access` |
| `extra.http.protocol` / `time_local` / `bytes` / `referer` / `user_agent` / `x_forwarded_for` | 仍在 `extra.http.*` |

推荐 `error_type`（开放扩展）：`deadlock`、`oom`、`conn_exhausted`、`auth_failed`、`constraint_violation`、`syntax_error`、`timeout`、`repl_lag`、`isr_shrink`、`disk_full`、`upstream_error`、`rate_limited`、`rebalance`、`corrupted`。
