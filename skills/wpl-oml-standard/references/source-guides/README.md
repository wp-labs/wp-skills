# 厂商源字段资料索引

这些文件是当前仓库接入厂商 `org-desc.md` 的归档副本，作用是保留源字段、样例和枚举证据；它们不是 SDM 目标结构，也不能覆盖 `new-standard.md`。

所有已接入模型的“来源证据 → SDM2 行为/实体/富化”目标映射统一见 [`sdm2-evidence-matrix.md`](sdm2-evidence-matrix.md)。矩阵按 `models/oml` 的每个业务模型列出主要证据字段、五个 `behavior` 目标、`subject/object` 类型、IP 富化来源和精确 `alert_cat_level` 汇总；厂商文档中的枚举仍以各自归档文件为准。

| package | 归档资料 | 备注 |
| --- | --- | --- |
| `360` | `360.md` | 360 全量日志字段与样例 |
| `dm_terminal` | `dm_terminal.md` | 北信源终端 |
| `leadsec` | `leadsec.md` | 网御星云 |
| `qax_firewall` | `qax_firewall.md`、`qax_bastion.md` | 字典映射使用 `qax_bastion`；源字段按实际 rule 与样本确认 |
| `tianqing` | `tianqing.md` | 天擎 |
| `sxf_ac` | `sxf_ac.md` | 深信服应用控制 |
| `sxf_edr` | `sxf_edr.md` | 深信服 EDR |
| `sxf_firewall` | `sxf_firewall.md` | 深信服防火墙 |
| `sxf_probe` | `sxf_probe.md` | 深信服流量探针 |
| `topas_audit` | `topas_audit.md` | 天融信审计 |
| `topas_bastion` | `topas_bastion.md` | 天融信堡垒机 |
| `topas_firewall` | `topas_firewall.md` | 天融信防火墙 |
| `topas_ips` | `topas_ips.md` | 天融信 IPS |
| `topas_topsentry` | `topas_topsentry.md` | 天融信入侵检测 |
| `topas_waf` | `topas_waf.md` | 天融信 WAF |
| `warp_ztna` | `warp_ztna.md` | 零信任网关（设备方字段文档暂缺，以 145 实收报文为准） |

当前 package 没有归档源文档（例如 `ngsoc`、`dm_fired_alerts`、`jhpt_api_access_log`、`sxf_vpn`）时，优先读用户提供的 `org-desc.md`；没有文档就按样本和本 skill 资料推断，不要输出 `NEEDS_INPUT`，也不能用相邻厂商资料代替。

## 逐条解析字段汇总

`parsed-fields/` 是已接入 package 的运行时解析证据归档。debug parse 接口的 `logs` 参数只接受一条原始日志，归档脚本会逐行提交 `data/in_dat/<package>/gen.dat`，记录每条样本的状态、WPL 捕获字段、运行时类型、代表值以及 OML 是否读取该字段。`.json` 用于机器核对，`.md` 用于人工审计；它们不能替代源文档，也不改变 SDM2 赋值口径。

接口返回的是字段结果，不提供稳定的命中 rule 名称；归档不臆造 rule 归属，而是同时保留 WPL 的 rule 字段声明和样本行号。需要逐 rule 审计时，以 `check_pipeline.py` 的 per-rule coverage 结果为准。

生成命令（本地 `127.0.0.1:8081` 已启动时）：

```bash
python3 .agents/skills/wpl-oml-standard/scripts/generate_source_field_summaries.py
```

| package | 解析字段汇总 |
| --- | --- |
| `360` | [`parsed-fields/360.md`](parsed-fields/360.md) / [`360.json`](parsed-fields/360.json) |
| `dm_fired_alerts` | [`parsed-fields/dm_fired_alerts.md`](parsed-fields/dm_fired_alerts.md) / [`dm_fired_alerts.json`](parsed-fields/dm_fired_alerts.json) |
| `dm_terminal` | [`parsed-fields/dm_terminal.md`](parsed-fields/dm_terminal.md) / [`dm_terminal.json`](parsed-fields/dm_terminal.json) |
| `jhpt_api_access_log` | [`parsed-fields/jhpt_api_access_log.md`](parsed-fields/jhpt_api_access_log.md) / [`jhpt_api_access_log.json`](parsed-fields/jhpt_api_access_log.json) |
| `leadsec` | [`parsed-fields/leadsec.md`](parsed-fields/leadsec.md) / [`leadsec.json`](parsed-fields/leadsec.json) |
| `ngsoc` | [`parsed-fields/ngsoc.md`](parsed-fields/ngsoc.md) / [`ngsoc.json`](parsed-fields/ngsoc.json) |
| `qax_firewall` | [`parsed-fields/qax_firewall.md`](parsed-fields/qax_firewall.md) / [`parsed-fields/qax_firewall.json`](parsed-fields/qax_firewall.json) |
| `sxf_edr` | [`parsed-fields/sxf_edr.md`](parsed-fields/sxf_edr.md) / [`parsed-fields/sxf_edr.json`](parsed-fields/sxf_edr.json) |
| `sxf_firewall` | [`parsed-fields/sxf_firewall.md`](parsed-fields/sxf_firewall.md) / [`parsed-fields/sxf_firewall.json`](parsed-fields/sxf_firewall.json) |
| `sxf_probe` | [`parsed-fields/sxf_probe.md`](parsed-fields/sxf_probe.md) / [`parsed-fields/sxf_probe.json`](parsed-fields/sxf_probe.json) |
| `sxf_vpn` | [`parsed-fields/sxf_vpn.md`](parsed-fields/sxf_vpn.md) / [`parsed-fields/sxf_vpn.json`](parsed-fields/sxf_vpn.json) |
| `tianqing` | [`parsed-fields/tianqing.md`](parsed-fields/tianqing.md) / [`parsed-fields/tianqing.json`](parsed-fields/tianqing.json) |
| `topas_audit` | [`parsed-fields/topas_audit.md`](parsed-fields/topas_audit.md) / [`parsed-fields/topas_audit.json`](parsed-fields/topas_audit.json) |
| `topas_bastion` | [`parsed-fields/topas_bastion.md`](parsed-fields/topas_bastion.md) / [`parsed-fields/topas_bastion.json`](parsed-fields/topas_bastion.json) |
| `topas_firewall` | [`parsed-fields/topas_firewall.md`](parsed-fields/topas_firewall.md) / [`parsed-fields/topas_firewall.json`](parsed-fields/topas_firewall.json) |
| `topas_ips` | [`parsed-fields/topas_ips.md`](parsed-fields/topas_ips.md) / [`parsed-fields/topas_ips.json`](parsed-fields/topas_ips.json) |
| `topas_topsentry` | [`parsed-fields/topas_topsentry.md`](parsed-fields/topas_topsentry.md) / [`parsed-fields/topas_topsentry.json`](parsed-fields/topas_topsentry.json) |
| `topas_waf` | [`parsed-fields/topas_waf.md`](parsed-fields/topas_waf.md) / [`parsed-fields/topas_waf.json`](parsed-fields/topas_waf.json) |

`sxf_ac` 当前没有 `data/in_dat/sxf_ac/gen.dat`，因此没有运行时字段汇总；`raw_log` 是通用原文复制规则，不作为厂商日志类型归档。

当前归档结果中 `topas_topsentry` 为 3/4 条 debug parse 成功；第 1 条使用 `recorder="attack"`，而现有 WPL 的 recorder 白名单不包含 `attack`，因此被明确记录为 FAIL，未在此步骤擅自修改 WPL。
