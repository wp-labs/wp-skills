#!/usr/bin/env python3
"""Build per-package WPL parse-field evidence for the source-guide archive.

The debug parser accepts one raw record per request.  This utility therefore
submits every non-empty sample line independently and writes a compact,
reviewable field inventory (Markdown plus JSON) under references/source-guides.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys
from typing import Any


SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parents[3]
PARSE_SCRIPT = Path(__file__).with_name("parse_wpl.py")
OUT_DIR = SCRIPT_DIR.parents[0] / "references" / "source-guides" / "parsed-fields"


def load_parse_module():
    spec = importlib.util.spec_from_file_location("parse_wpl", PARSE_SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot import {PARSE_SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def field_items(response: Any) -> list[dict[str, Any]]:
    """Extract the parser's typed ``fields.items`` representation."""
    if not isinstance(response, dict):
        return []
    fields = response.get("fields")
    if not isinstance(fields, dict) or not isinstance(fields.get("items"), list):
        return []
    items: list[dict[str, Any]] = []
    for item in fields["items"]:
        if not isinstance(item, dict) or not item.get("name"):
            continue
        value = item.get("value")
        if isinstance(value, dict) and len(value) == 1:
            value = next(iter(value.values()))
        items.append({"name": str(item["name"]), "runtime_type": str(item.get("meta") or "unknown"), "value": value})
    return items


def compact(value: Any, limit: int = 180) -> str:
    text = json.dumps(value, ensure_ascii=False, separators=(",", ":")) if isinstance(value, (dict, list)) else str(value)
    text = text.replace("\n", " ").replace("|", "\\|")
    return text if len(text) <= limit else text[: limit - 1] + "…"


def parse_wpl_rules(module: Any, package: str) -> dict[str, set[str]]:
    path = ROOT / "models" / "wpl" / package / "parse.wpl"
    if not path.exists():
        return {}
    # Reuse the gate's rule-aware extractor when available.  It handles
    # aliases, Unicode names and anonymous ``_@`` captures consistently.
    check_path = Path(__file__).with_name("check_pipeline.py")
    spec = importlib.util.spec_from_file_location("check_pipeline_for_summary", check_path)
    if spec is None or spec.loader is None:
        return {}
    check = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = check
    spec.loader.exec_module(check)
    return check.wpl_fields_by_rule(path, [])


def oml_reads(package: str) -> set[str]:
    reads: set[str] = set()
    for path in (ROOT / "models" / "oml" / package).rglob("*.oml"):
        text = path.read_text(encoding="utf-8")
        # Include every source name inside read(option:[...]) as well as the
        # simple read(name) form.  Temporary names remain harmless here; the
        # inventory compares only the concrete parser field names.
        for call in re.findall(r"\bread\(\s*([^)]*)\)", text, re.S):
            reads.update(re.findall(r"\b[A-Za-z_][A-Za-z0-9_]*\b", call))
    return reads


def parse_package(package: str, parser: Any, timeout: float) -> dict[str, Any]:
    sample = ROOT / "data" / "in_dat" / package / "gen.dat"
    wpl_path = ROOT / "models" / "wpl" / package / "parse.wpl"
    lines = [line for line in sample.read_text(encoding="utf-8").splitlines() if line.strip()]
    urls = [parser.LOCAL]
    results: list[dict[str, Any] | None] = [None] * len(lines)
    # The service is local and handles bounded parallel requests.  Keeping
    # this at eight avoids a long serial round trip while not flooding it.
    with ThreadPoolExecutor(max_workers=min(8, len(lines) or 1)) as pool:
        futures = {pool.submit(parser.parse_one, wpl_path.read_text(encoding="utf-8"), line, urls, timeout): i
                   for i, line in enumerate(lines)}
        for future in as_completed(futures):
            results[futures[future]] = future.result()

    stats: dict[str, dict[str, Any]] = {}
    records: list[dict[str, Any]] = []
    for i, (line, result) in enumerate(zip(lines, results), 1):
        result = result or {"status": "FAIL", "error": "missing parser result"}
        record: dict[str, Any] = {"line_no": i, "status": result.get("status"), "fields": []}
        if result.get("status") == "OK":
            items = field_items(result.get("response"))
            for item in items:
                record["fields"].append(item["name"])
                entry = stats.setdefault(item["name"], {"runtime_types": set(), "records": [], "sample_values": []})
                entry["runtime_types"].add(item["runtime_type"])
                entry["records"].append(i)
                value = compact(item.get("value"))
                if value not in entry["sample_values"] and len(entry["sample_values"]) < 3:
                    entry["sample_values"].append(value)
        else:
            record["error"] = result.get("error") or result.get("errors")
        records.append(record)

    reads = oml_reads(package)
    fields = {
        name: {
            "runtime_types": sorted(value["runtime_types"]),
            "observed_records": value["records"],
            "sample_values": value["sample_values"],
            "oml_read": name in reads,
        }
        for name, value in sorted(stats.items())
    }
    rules = {rule: sorted(values) for rule, values in sorted(parse_wpl_rules(parser, package).items())}
    return {
        "package": package,
        "wpl": str(wpl_path.relative_to(ROOT)),
        "sample": str(sample.relative_to(ROOT)),
        "sample_sha256": hashlib.sha256(sample.read_bytes()).hexdigest(),
        "input_count": len(lines),
        "parse_ok": sum(record["status"] == "OK" for record in records),
        "parse_fail": sum(record["status"] == "FAIL" for record in records),
        "parse_not_run": sum(record["status"] == "NOT_RUN" for record in records),
        "wpl_rules": rules,
        "fields": fields,
        "records": records,
    }


def markdown(document: dict[str, Any]) -> str:
    lines = [
        f"# WPL 解析字段汇总：`{document['package']}`", "",
        "> 本表由本地 debug parse 逐条生成；它是 I–N 字段证据归档，不替代 `org-desc.md` 或 SDM2 Schema。",
        "",
        f"- WPL：`{document['wpl']}`",
        f"- 样本：`{document['sample']}`",
        f"- 样本 SHA-256：`{document['sample_sha256']}`（用于保证重复生成结果可复核）",
        f"- 输入：{document['input_count']} 条；逐条解析成功：{document['parse_ok']}；失败：{document['parse_fail']}；未运行：{document['parse_not_run']}",
        "",
        "## 字段汇总", "",
        "| 源字段 | 运行时类型 | 出现样本行 | 代表值（最多 3 个） | OML 是否读取 |",
        "| --- | --- | ---: | --- | --- |",
    ]
    for name, value in document["fields"].items():
        lines.append(f"| `{name}` | `{', '.join(value['runtime_types'])}` | {', '.join(map(str, value['observed_records']))} | {'；'.join(value['sample_values'])} | {'是' if value['oml_read'] else '否'} |")
    lines += ["", "## WPL rule 字段声明", "", "| rule | 捕获字段 |", "| --- | --- |"]
    for rule, fields in document["wpl_rules"].items():
        lines.append(f"| `{rule}` | {', '.join(f'`{field}`' for field in fields) or '（无命名捕获）'} |")
    lines += ["", "## 逐条解析状态", "", "| 样本行 | 状态 | 字段数 | 错误 |", "| ---: | --- | ---: | --- |"]
    for record in document["records"]:
        error = compact(record.get("error", ""), 220)
        lines.append(f"| {record['line_no']} | `{record['status']}` | {len(record['fields'])} | {error} |")
    return "\n".join(lines) + "\n"


def main() -> int:
    import argparse

    parser_args = argparse.ArgumentParser(description=__doc__)
    parser_args.add_argument("--package", action="append", help="package to generate; defaults to every package with WPL and gen.dat")
    parser_args.add_argument("--timeout", type=float, default=15)
    args = parser_args.parse_args()
    packages = args.package or sorted(
        path.parent.name
        for path in (ROOT / "models" / "wpl").glob("*/parse.wpl")
        if (ROOT / "data" / "in_dat" / path.parent.name / "gen.dat").exists() and path.parent.name != "raw_log"
    )
    parser = load_parse_module()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    failures = 0
    for package in packages:
        print(f"[{package}] parsing", flush=True)
        document = parse_package(package, parser, args.timeout)
        target = OUT_DIR / f"{package}.json"
        target.write_text(json.dumps(document, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        target.with_suffix(".md").write_text(markdown(document), encoding="utf-8")
        if document["parse_fail"] or document["parse_not_run"]:
            failures += 1
        print(f"[{package}] {document['parse_ok']}/{document['input_count']} OK", flush=True)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
