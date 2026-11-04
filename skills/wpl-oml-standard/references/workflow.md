# WPL/OML 生成、富化与验证流程

## 总体流程

```mermaid
flowchart TD
    A[入口：厂商 package + org-desc.md + data/in_dat 样本] --> B[盘点规则、OML、样本和 source 配置]
    B --> C{文档和样本足够?}
    C -- 否 --> AA[按样本和本 skill 资料自行建模，不询问]
    C -- 是 --> D{已有 WPL?}
    D -- 否 --> E[按文档生成 WPL 与规则标签]
    D -- 是 --> F[审计规则命中、字段类型和路由]
    E --> G[解析字段审计]
    F --> G
    G --> I[已有 WPL：确认规则存在与路由]
    I --> J[检查 package/rule 与 OML 入口]
    J --> K[按样本逐行调用本地 debug parse]
    K --> L{本地接口可用?}
    L -- 是 --> M[使用 127.0.0.1 接口]
    L -- 否 --> N{远程接口可用且明确允许?}
    N -- 是 --> O[使用 station.warpparse.ai]
    N -- 否 --> P[标记 NOT_RUN，不声称字段完整]
    M --> Q[记录命中 rule、全部字段、样本值、运行时类型]
    O --> Q
    P --> Q
    Q --> R[逐项审计 OML 覆盖与漏字段]
    R --> H[按新行为信封生成/重建 OML]
    H --> S[统一临时值、枚举、IP 富化和对象投影]
    S --> T[静态检查全部 OML]
    T --> U[将目标样本配置到 source.file]
    U --> V[清空 data/out_dat/all.json 与 raw_log.json]
    V --> W[一次 wparse batch]
    W --> X[检查 all/raw 数量、来源相关性、物理 Schema、ref_id、Doris 投影]
    X --> Y{阻断门禁通过?}
    Y -- 否 --> Z[修复 WPL/OML/契约后回到 T]
    Y -- 是 --> AB[输出报告与样例]
```

## 全量

用户说「全量」时，按 `SKILL.md` 的「全量」节执行，不改 WPL/OML。除 `raw_log` 外每个 package 使用 `data/in_dat/<package>/gen.dat`；样本缺失或为 0 字节时，从 `models/wpl/<package>/sample.dat` 补出。一次加载全部规则，按厂商把启用的 file source 改成 `"<package>/gen.dat"` 后执行 `wparse batch -p`，结束后恢复 `"gen.dat"`。

结果覆盖仓库根目录 `batch-hit-stats.md`。输入条数和本厂商命中条数不一致时，在文档最开头单列，并在总表和分节中用粗体标出厂商名。跨包接走、进入 default、缺少样本都属于不一致。

## 四类入口场景

| 场景 | 处理方式 |
| --- | --- |
| 只有样本，无工程/文档 | 按样本和本 skill 资料生成 WPL 与 OML，写入 `~/wpl-oml/<package>/`，不询问 |
| 文档 + 样本，无规则 | 读取 `org-desc.md` 的字段/枚举，生成 WPL，再生成 OML |
| 已有 WPL + OML | 不改变业务语义，检查规则命中、字段消费、行为信封和富化 |
| WPL 存在、OML 缺失/不合规 | 先修复 WPL 消费，再按同一证据重建 OML |
| 新规范复核 | 全仓搜索旧平面根、旧枚举和旧 outcome 赋值，删除旧路径后重跑 package |
| 新增字段 | 按 `references/field-redaction.md` 判断含义、用途、读者和脱敏方法后再写入；不回溯历史字段 |

## 唯一验证入口

```bash
python3 .agents/skills/wpl-oml-standard/scripts/check_pipeline.py \
  --package <package> \
  --sample data/in_dat/<package>/gen.dat \
  --clear-output --run-batch
```

脚本默认只启动一次 `wpadm check`、一轮逐行本地 debug parse（接口每次只接受一条原始日志）和一次 `wparse batch`（可显式跳过其中一项并标记 `NOT_RUN`），在同一进程内完成：

- WPL/OML 静态检查；
- 目标样本行数与业务/raw 双路数量；
- `raw_msg` 与输入行的多重集合一致性；
- 新行为信封 Schema、五个顶层兼容字段、枚举、对象和 `ref_id` 检查；
- 时间戳和字符串长度、Doris 物理投影检查；
- `git diff --check`。

不再逐事件启动多个旧 validator，也不依赖历史输出。解析证据只在根目录 `.wpl-check` 短暂落盘，默认在报告后清理（需留档时加 `--keep-evidence`）。批处理前备份 source 配置和输出文件；`--clear-output` 明确清空目标输出，运行后保留本轮结果供人工核对。只修改 source 的 `file` 参数指向样本，不改 WPL/OML 语义。

## 门禁状态

- `OK`：本地可执行的阻断门禁全部通过。
- `FAIL`：语法、确定性 Schema、数量、投影或枚举错误。
- `NEEDS_INPUT`：仅当样本本身被截断、无法判断格式时使用。缺少工程路径或 `org-desc.md` 不是 `NEEDS_INPUT`。
- `NOT_RUN`：本地解析服务或 GeoIP/资产服务不可用；不得伪造富化结果。

`data/in_dat/<package>/gen.dat` 是正向样本，每行应产生一条业务事件和一条 raw 事件。明确 ignore、截断续行和无规则噪声放在独立负向样本，不用少输出掩盖问题。
