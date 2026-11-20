#!/usr/bin/env python3
"""只读盘点「类型层待定池」（04-knowledge/structure/taxonomy/other-pool.yml）。

本池不是第 13 类知识元，也不是任何类型的 sub_type：入池对象不建卡、不进类型统计，
只保留完整记录。本脚本只回答三件事：

1. 池内条目是否写全（id / date / label / summary / proposed_kind / sources /
   rejected_types / verdict），裁决是否为四种之一，非 undecided 是否写了理由；
2. 每个 proposed_kind 是否已触发涌现阈值（>= 5 个同类项，或 >= 3 个独立来源）；
3. 本池是否被错误地放进了 04-knowledge/units/（那会让它变成第 13 类）。

只读、不阻断、不改写。退出码：
- 0：扫描完成（无论是否触发阈值）
- 2：池文件缺失或无法解析
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover
    print("FAIL: 需要 PyYAML；请在项目虚拟环境中运行", file=sys.stderr)
    raise SystemExit(2)

BASE = Path(__file__).resolve().parents[1]
POOL = BASE / "04-knowledge" / "structure" / "taxonomy" / "other-pool.yml"
REGISTRY = BASE / "01-domain" / "taxonomy-registry.yml"
UNITS = BASE / "04-knowledge" / "units"

REQUIRED_ENTRY_FIELDS = (
    "id", "date", "label", "summary", "proposed_kind",
    "sources", "rejected_types", "verdict", "verdict_reason",
)


def load_yaml(path: Path, label: str) -> dict:
    if not path.is_file():
        print(f"FAIL: {label}不存在: {path}", file=sys.stderr)
        raise SystemExit(2)
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        print(f"FAIL: {label}无法解析: {exc}", file=sys.stderr)
        raise SystemExit(2)
    if not isinstance(data, dict):
        print(f"FAIL: {label}顶层不是映射", file=sys.stderr)
        raise SystemExit(2)
    return data


def entry_issues(entries: list, verdicts: set[str], type_names: set[str]) -> list[dict]:
    issues: list[dict] = []
    seen_ids: set[str] = set()
    for index, entry in enumerate(entries):
        where = f"entries[{index}]"
        if not isinstance(entry, dict):
            issues.append({"entry": where, "issue": "not_a_mapping"})
            continue
        entry_id = entry.get("id")
        if isinstance(entry_id, str):
            where = entry_id
            if entry_id in seen_ids:
                issues.append({"entry": where, "issue": "duplicate_id"})
            seen_ids.add(entry_id)
        for field in REQUIRED_ENTRY_FIELDS:
            if field not in entry:
                issues.append({"entry": where, "issue": f"missing_{field}"})
                continue
            value = entry[field]
            if field in ("sources", "rejected_types") and not isinstance(value, list):
                issues.append({"entry": where, "issue": f"{field}_not_list"})
            if field in ("label", "summary", "proposed_kind", "verdict") and not str(value).strip():
                issues.append({"entry": where, "issue": f"empty_{field}"})

        kind = entry.get("proposed_kind")
        if isinstance(kind, str) and kind.strip() and kind.strip() in type_names:
            # 同类项标签与已登记类型同名，说明它本该被并入而不是留在池里。
            issues.append({"entry": where, "issue": "proposed_kind_equals_registered_type", "kind": kind})

        verdict = entry.get("verdict")
        if isinstance(verdict, str) and verdict not in verdicts:
            issues.append({"entry": where, "issue": "unknown_verdict", "verdict": verdict})
        if isinstance(verdict, str) and verdict != "undecided" and verdict in verdicts:
            if not str(entry.get("verdict_reason", "")).strip():
                issues.append({"entry": where, "issue": "verdict_without_reason"})

        for source in entry.get("sources") or []:
            if not isinstance(source, dict) or not str(source.get("ref", "")).strip():
                issues.append({"entry": where, "issue": "source_without_ref"})
        if isinstance(entry.get("sources"), list) and not entry["sources"]:
            issues.append({"entry": where, "issue": "no_sources"})
    return issues


def group_by_kind(entries: list, threshold: dict) -> list[dict]:
    same_min = int(threshold.get("same_kind_min", 0))
    source_min = int(threshold.get("independent_sources_min", 0))
    groups: dict[str, dict] = {}
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        kind = str(entry.get("proposed_kind", "")).strip()
        if not kind:
            continue
        group = groups.setdefault(kind, {"proposed_kind": kind, "items": [], "sources": set()})
        group["items"].append(entry.get("id") or entry.get("label") or "?")
        for source in entry.get("sources") or []:
            if isinstance(source, dict):
                ref = str(source.get("ref", "")).strip()
                if ref:
                    group["sources"].add(ref)
    result = []
    for kind in sorted(groups):
        group = groups[kind]
        item_count = len(group["items"])
        source_count = len(group["sources"])
        triggered = (same_min > 0 and item_count >= same_min) or (
            source_min > 0 and source_count >= source_min
        )
        result.append({
            "proposed_kind": kind,
            "item_count": item_count,
            "source_count": source_count,
            "independent_sources": sorted(group["sources"]),
            "ids": group["items"],
            "triggered": triggered,
            "reason": (
                f"同类项 {item_count} >= {same_min}" if same_min > 0 and item_count >= same_min
                else f"独立来源 {source_count} >= {source_min}" if source_min > 0 and source_count >= source_min
                else ""
            ),
        })
    return result


def placement_issues() -> list[str]:
    issues: list[str] = []
    if POOL.parent == UNITS or UNITS in POOL.parents:
        issues.append(f"池文件位于 04-knowledge/units/ 内，会被统计成第 13 类：{POOL}")
    pool_inside_units = (BASE / "04-knowledge" / "units" / "other-pool.yml").is_file()
    if pool_inside_units:
        issues.append("04-knowledge/units/ 下出现了 other-pool.yml")
    for candidate in ("other", "others", "other_pool", "other-pool", "pool"):
        if (UNITS / candidate).is_dir():
            issues.append(f"04-knowledge/units/{candidate}/ 存在，会让待定池变成第 13 类")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="只读盘点类型层待定池")
    parser.add_argument("--json", action="store_true", help="只输出 JSON")
    args = parser.parse_args()

    pool = load_yaml(POOL, "待定池")
    registry = load_yaml(REGISTRY, "taxonomy-registry.yml")

    threshold = pool.get("threshold") if isinstance(pool.get("threshold"), dict) else {}
    verdicts = {str(v) for v in (pool.get("verdicts") or [])}
    pending = str(pool.get("pending_verdict") or "undecided")
    verdicts.add(pending)
    type_names = set((registry.get("types") or {}).keys())
    entries = pool.get("entries") or []
    if not isinstance(entries, list):
        print("FAIL: 待定池 entries 不是列表", file=sys.stderr)
        raise SystemExit(2)

    issues = entry_issues(entries, verdicts, type_names)
    placement = placement_issues()
    groups = group_by_kind(entries, threshold)
    triggered = [group for group in groups if group["triggered"]]
    undecided = [e for e in entries if isinstance(e, dict) and e.get("verdict") == "undecided"]

    report = {
        "pool_version": pool.get("version"),
        "status": pool.get("status"),
        "threshold": threshold,
        "entry_count": len(entries),
        "undecided_count": len(undecided),
        "groups": groups,
        "triggered_groups": triggered,
        "entry_issues": issues,
        "placement_issues": placement,
        "counted_in_type_statistics": False,
        "blocking": False,
    }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0

    print(f"类型层待定池 v{report['pool_version']}（{report['status']}）")
    print(
        "涌现阈值：同类项 >= {same} 或独立来源 >= {src}".format(
            same=threshold.get("same_kind_min", "?"),
            src=threshold.get("independent_sources_min", "?"),
        )
    )
    print(f"池内条目：{len(entries)} 条（其中待裁决 {len(undecided)} 条）")
    print("条目完整性问题：" f"{len(issues)} 条")
    for issue in issues:
        print(f"  - {issue['entry']}: {issue['issue']}")
    print("同类项分组：")
    if not groups:
        print("  （空）")
    for group in groups:
        flag = "★ 已触发" if group["triggered"] else "未触发"
        print(
            f"  - {group['proposed_kind']}：{group['item_count']} 项 / "
            f"{group['source_count']} 个独立来源 → {flag}"
            + (f"（{group['reason']}）" if group["reason"] else "")
        )
        for ref in group["independent_sources"]:
            print(f"      来源：{ref}")
    print(f"已触发阈值：{len(triggered)} 组" + ("；须做涌现判断并写明裁决" if triggered else ""))
    print("放置检查：" + ("通过（不在 04-knowledge/units/ 内，不计入类型统计）" if not placement else "失败"))
    for issue in placement:
        print(f"  - {issue}")
    print("结论：只读盘点完成；本脚本不阻断、不建卡、不改写。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
