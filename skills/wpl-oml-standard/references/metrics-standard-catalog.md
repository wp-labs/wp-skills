# Agent 指标帧规范（VictoriaMetrics 导入形状）

本 skill 的指标输出域与运行日志、SDM2 行为信封分域：指标帧 **不是** `sdm_event_behavior`，也 **不是** `app_log` / `infra_log`。不要套 `meta` / `event_kind` / `behavior`，不要做 GeoIP / 资产富化，不要为指标补 `dev_ip`。

当前唯一落地规则：

```text
name : agent_uplink_metrics_frame
rule : agent_uplink/agent_uplink_metrics_frame
```

OML 骨架：`references/templates/oml-metrics-skeleton.oml`。采集端 `agent_uplink` 的 WPL 已提取指标名、标签以及 `values` / `timestamps`；只改技能或 OML 时不要顺带改该 WPL。

## 物理形状

VictoriaMetrics 导入帧：

- `metric`：对象，键为标签名，值为字符串。指标名写在 `metric.__name__`。
- `values`：采样值数组，来源字段 `values`。
- `timestamps`：与 `values` 等长的时间戳数组，来源字段 `timestamps`。

标签一律 `read(metric/<标签>)`，来源没有的键不要补造。禁止把标签再平铺成顶层 `metric_*` 作为本域的标准输出（采集端若仍保留平铺字段，那是另一路消费者，本域只保证 VM 形状）。

## `metric` 标签闭集（按样本有则输出）

| 标签 | 来源路径 | 说明 |
|---|---|---|
| `__name__` | `metric/__name__` | 指标名 |
| `agent` | `metric/agent` | Agent 标识 |
| `instance` | `metric/instance` | 实例 |
| `kind` | `metric/kind` | 指标类别 |
| `target_ref` | `metric/target_ref` | 观测目标引用 |
| `resource_ref` | `metric/resource_ref` | 资源引用 |
| `unit` | `metric/unit` | 单位 |
| `disk_role` | `metric/disk_role` | 磁盘角色 |
| `mountpoint` | `metric/mountpoint` | 挂载点 |
| `fstype` | `metric/fstype` | 文件系统类型 |
| `state` | `metric/state` | 状态 |
| `cpu` | `metric/cpu` | CPU |
| `mode` | `metric/mode` | 模式 |
| `target_kind` | `metric/target_kind` | 目标类型 |
| `outcome` | `metric/outcome` | 结果（指标标签，不是 `behavior.outcome`） |
| `device` | `metric/device` | 设备 |
| `namespace` | `metric/namespace` | 命名空间 |
| `pod` | `metric/pod` | Pod |
| `container` | `metric/container` | 容器 |
| `env` | `metric/env` | 环境 |
| `cluster` | `metric/cluster` | 集群 |
| `app` | `metric/app` | 应用 |
| `role` | `metric/role` | 角色 |
| `shard` | `metric/shard` | 分片 |
| `tier` | `metric/tier` | 层级 |
| `region` | `metric/region` | 区域 |
| `zone` | `metric/zone` | 可用区 |
| `tenant_id` | `metric/tenant_id` | 租户（标签值，不要改写成行为信封常量） |
| `host_ip` | `metric/host_ip` | 主机 IP |
| `host_name` | `metric/host_name` | 主机名 |
| `os` | `metric/os` | 操作系统 |
| `arch` | `metric/arch` | 架构 |
| `kernel` | `metric/kernel` | 内核 |
| `group` | `metric/group` | 分组 |

顶层：

| 字段 | 来源 | 说明 |
|---|---|---|
| `values` | `values` | 采样值数组 |
| `timestamps` | `timestamps` | 时间戳数组，须与 `values` 等长 |
