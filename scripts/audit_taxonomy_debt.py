#!/usr/bin/env python3
"""只读盘点 taxonomy 契约债务。

读取 `01-domain/taxonomy-registry.yml`（唯一机读源），检查：
1. 每个类型是否写全 axis、decision_question、sub_type_questions、designed_sub_types；
2. sub_type_questions 的键是否与 sub_types 完全一致；
3. designed_sub_types 是否为 sub_types 的子集；
4. `04-knowledge/units/` 下已登记卡片的 `type` / `sub_type` 是否落在契约内；
5. 外部只读语料（PNP-KU / INFO-KU 的既成登记）是否出现枚举外 `type` / `sub_type`。

外部语料扫描是**必扫**而非可选：漏扫会让「0 条」冒充「没有历史非法值」。
路径不存在时明确报「未扫描」，不报 0。

本脚本只读、不阻断、不改写任何文件。退出码：
- 0：扫描完成（无论是否发现债务）
- 2：契约文件缺失或无法解析
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

try:
    import yaml
except ModuleNotFoundError:  # pragma: no cover - 环境缺少依赖时给出可读错误
    print("FAIL: 需要 PyYAML；请在项目虚拟环境中运行", file=sys.stderr)
    raise SystemExit(2)

BASE = Path(__file__).resolve().parents[1]
REGISTRY = BASE / "01-domain" / "taxonomy-registry.yml"
UNITS = BASE / "04-knowledge" / "units"

# 外部只读语料：相对本仓库实际所在的 `知识元分析/` 目录。
# 这些不是本系统的受控知识库，只用于盘点历史登记与当前契约的差异。
DEFAULT_CORPUS_ROOT = BASE.parent / "知识元分析"
EXTERNAL_CORPORA = (
    ("PNP-KU", Path("PNP-KU") / "知识元"),
    ("INFO-KU", Path("INFO-KU") / "examples"),
)

FRONTMATTER_RE = re.compile(r"\A(?:﻿)?---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)
SCALAR_RE = r"^{field}\s*:\s*(.+?)\s*$"


def scalar(frontmatter: str, field: str) -> str:
    match = re.search(SCALAR_RE.format(field=re.escape(field)), frontmatter, re.MULTILINE)
    if not match:
        return ""
    return match.group(1).strip().strip('"').strip("'")


def load_registry() -> dict:
    if not REGISTRY.is_file():
        print(f"FAIL: 契约文件不存在: {REGISTRY}", file=sys.stderr)
        raise SystemExit(2)
    try:
        data = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        print(f"FAIL: 契约文件无法解析: {exc}", file=sys.stderr)
        raise SystemExit(2)
    if not isinstance(data, dict) or not isinstance(data.get("types"), dict):
        print("FAIL: 契约文件缺少 types 映射", file=sys.stderr)
        raise SystemExit(2)
    return data


def contract_gaps(types: dict) -> list[dict]:
    gaps: list[dict] = []
    for name, entry in types.items():
        required = ("directory", "role", "axis", "decision_question", "sub_types",
                    "sub_type_questions", "designed_sub_types")
        for field in required:
            if field not in entry:
                gaps.append({"type": name, "issue": f"missing_{field}"})
        sub_types = entry.get("sub_types") or []
        questions = entry.get("sub_type_questions")
        if not isinstance(questions, dict):
            gaps.append({"type": name, "issue": "sub_type_questions_not_mapping"})
        elif set(questions) != set(sub_types):
            gaps.append({
                "type": name,
                "issue": "sub_type_questions_mismatch",
                "unasked": sorted(set(sub_types) - set(questions)),
                "orphan": sorted(set(questions) - set(sub_types)),
            })
        designed = entry.get("designed_sub_types")
        if isinstance(designed, list) and not set(designed) <= set(sub_types):
            gaps.append({
                "type": name,
                "issue": "designed_sub_types_not_subset",
                "extra": sorted(set(designed) - set(sub_types)),
            })
    return gaps


def scan_units(types: dict) -> dict:
    dir_to_type = {
        entry.get("directory"): name
        for name, entry in types.items()
        if isinstance(entry, dict) and entry.get("directory")
    }
    invalid_sub_type: list[dict] = []
    type_conflicts: list[dict] = []
    sub_type_debt: list[dict] = []
    registered = 0

    if not UNITS.is_dir():
        return {
            "registered_units": 0,
            "invalid_sub_type": [],
            "type_conflicts": [],
            "sub_type_missing": [],
        }

    for path in sorted(UNITS.glob("*/*.md")):
        directory = path.parent.name
        expected_type = dir_to_type.get(directory)
        text = path.read_text(encoding="utf-8")
        match = FRONTMATTER_RE.match(text)
        frontmatter = match.group(1) if match else ""
        if not frontmatter:
            continue
        registered += 1
        actual_type = scalar(frontmatter, "type")
        actual_sub = scalar(frontmatter, "sub_type")
        rel = path.relative_to(BASE).as_posix()

        if expected_type and actual_type and actual_type != expected_type:
            type_conflicts.append({"file": rel, "expected": expected_type, "actual": actual_type})

        type_name = expected_type or actual_type
        entry = types.get(type_name) if type_name else None
        if not isinstance(entry, dict):
            continue
        allowed = entry.get("sub_types") or []
        if not actual_sub:
            sub_type_debt.append({"file": rel, "type": type_name, "issue": "sub_type_missing"})
            continue
        if actual_sub not in allowed:
            invalid_sub_type.append({
                "file": rel,
                "type": type_name,
                "sub_type": actual_sub,
                "allowed": allowed,
            })

    return {
        "registered_units": registered,
        "invalid_sub_type": invalid_sub_type,
        "type_conflicts": type_conflicts,
        "sub_type_missing": sub_type_debt,
    }


def scan_corpus(types: dict, label: str, directory: Path) -> dict:
    """扫描外部只读语料的既成登记。未找到目录时 scanned=False，绝不报 0。"""
    result = {
        "label": label,
        "path": str(directory),
        "scanned": False,
        "files": 0,
        "invalid_type": [],
        "invalid_sub_type": [],
        "sub_type_absent": 0,
    }
    if not directory.is_dir():
        return result

    result["scanned"] = True
    for path in sorted(directory.glob("*.md")):
        match = FRONTMATTER_RE.match(path.read_text(encoding="utf-8"))
        if not match:
            continue
        frontmatter = match.group(1)
        result["files"] += 1
        rel = f"{label}/{path.name}"
        actual_type = scalar(frontmatter, "type")
        actual_sub = scalar(frontmatter, "sub_type")

        entry = types.get(actual_type)
        if not isinstance(entry, dict):
            result["invalid_type"].append({"file": rel, "type": actual_type})
            continue
        # 原语料本身没有子类型制度，未登记 sub_type 不是债务，只计数。
        if not actual_sub:
            result["sub_type_absent"] += 1
            continue
        allowed = entry.get("sub_types") or []
        if actual_sub not in allowed:
            result["invalid_sub_type"].append({
                "file": rel,
                "type": actual_type,
                "sub_type": actual_sub,
                "allowed": allowed,
            })
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="只读盘点 taxonomy 契约债务")
    parser.add_argument("--json", action="store_true", help="只输出 JSON")
    parser.add_argument(
        "--corpus-root",
        default=str(DEFAULT_CORPUS_ROOT),
        help="外部只读语料根目录（其下应含 PNP-KU/知识元 与 INFO-KU/examples）",
    )
    parser.add_argument(
        "--no-corpus",
        action="store_true",
        help="跳过外部语料扫描；输出会显式标注为「未扫描」，不会显示 0",
    )
    args = parser.parse_args()

    data = load_registry()
    types = data["types"]
    gaps = contract_gaps(types)
    units = scan_units(types)
    designed = {
        name: list(entry.get("designed_sub_types") or [])
        for name, entry in types.items()
        if isinstance(entry, dict) and entry.get("designed_sub_types")
    }

    corpus_root = Path(args.corpus_root)
    if args.no_corpus:
        corpora = [
            {
                "label": label,
                "path": str(corpus_root / relative),
                "scanned": False,
                "skipped_by_flag": True,
                "files": 0,
                "invalid_type": [],
                "invalid_sub_type": [],
                "sub_type_absent": 0,
            }
            for label, relative in EXTERNAL_CORPORA
        ]
    else:
        corpora = [
            scan_corpus(types, label, corpus_root / relative)
            for label, relative in EXTERNAL_CORPORA
        ]

    corpus_invalid_sub = sum(len(item["invalid_sub_type"]) for item in corpora)
    corpus_invalid_type = sum(len(item["invalid_type"]) for item in corpora)

    report = {
        "registry_version": data.get("version"),
        "type_count": len(types),
        "contract_gaps": gaps,
        "designed_sub_types": designed,
        "registered_units": units["registered_units"],
        "invalid_sub_type": units["invalid_sub_type"],
        "invalid_sub_type_total": len(units["invalid_sub_type"]) + corpus_invalid_sub,
        "type_conflicts": units["type_conflicts"],
        "sub_type_missing_count": len(units["sub_type_missing"]),
        "external_corpora": corpora,
        "external_invalid_type_total": corpus_invalid_type,
        "external_invalid_sub_type_total": corpus_invalid_sub,
        "blocking": False,
    }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0

    print(f"taxonomy-registry.yml v{report['registry_version']}：{report['type_count']} 个类型")
    print(f"契约缺项：{len(gaps)} 条")
    for gap in gaps:
        print(f"  - {gap['type']}: {gap['issue']}")
    designed_total = sum(len(v) for v in designed.values())
    print(f"designed_sub_types（严格模式债务，不阻断）：{designed_total} 个值")

    empty_scan = units["registered_units"] == 0
    scan_note = "（0 卡，不代表校验通过）" if empty_scan else ""
    print(f"[受控知识库] 已登记卡片：{units['registered_units']} 条{scan_note}")
    if empty_scan:
        print("  ⚠ 本节各计数均为空扫结果，0 不代表校验通过；受控库尚无卡片可比对。")
    print(f"  枚举外 sub_type：{len(units['invalid_sub_type'])} 条{scan_note}")
    for item in units["invalid_sub_type"]:
        print(f"    - {item['file']}：{item['sub_type']}")
    print(f"  类型冲突：{len(units['type_conflicts'])} 条{scan_note}")
    for item in units["type_conflicts"]:
        print(f"    - {item['file']}：目录={item['expected']}，frontmatter={item['actual']}")
    print(
        f"  缺少 sub_type：{len(units['sub_type_missing'])} 条{scan_note}"
        "（建卡必需字段缺失；与 audit_repo 的 REQUIRED_AT_CREATION_FIELDS 同口径）"
    )

    print("[外部只读语料]（不阻断；既成登记，只用于暴露冲突）")
    for item in corpora:
        if not item["scanned"]:
            reason = "按 --no-corpus 跳过" if item.get("skipped_by_flag") else "路径不存在"
            print(f"  {item['label']}：**未扫描**（{reason}：{item['path']}）")
            continue
        print(
            f"  {item['label']}：已扫描 {item['files']} 条"
            f"｜sub_type 未登记 {item['sub_type_absent']} 条"
            "（外部只读语料：登记不阻断，不计入受控库结构错误）"
            f"｜枚举外 type {len(item['invalid_type'])} 条"
            f"｜枚举外 sub_type {len(item['invalid_sub_type'])} 条"
        )
        for bad in item["invalid_type"]:
            print(f"    - {bad['file']}：type={bad['type']}")
        for bad in item["invalid_sub_type"]:
            print(f"    - {bad['file']}：{bad['type']}.{bad['sub_type']}")

    print(
        "枚举外 sub_type 合计："
        f"{report['invalid_sub_type_total']} 条"
        f"（受控知识库 {len(units['invalid_sub_type'])} + 外部语料 {corpus_invalid_sub}）"
    )
    print("结论：只读盘点完成；本脚本不阻断、不自动改写。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
