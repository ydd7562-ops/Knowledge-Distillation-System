"""译名字段的「是否必填 / 是否适用」唯一权威。

为什么需要这个模块
------------------
`01-domain/fields.md` 1.2 规定：

- `name_original` / `language_original` 是**条件必填**（原文非英文时），
- `name_zh` / `translation_status` 之类是**翻译索引层派生物**，中文名与英文名已在
  `title` 里，写进卡片属冗余，违反契约「不写冗余」。

因此「译名字段覆盖率」不能按「分母减分子」直算——**条件不适用不等于缺失**。
同一件事曾经在计分路径与 backlog 路径各写了一套算法，导致口径分裂（计分豁免、
backlog 不豁免）。本模块是该判定的唯一实现，其他脚本一律从这里导入，不得各自
保留字段清单或缺口算法。
"""
from __future__ import annotations

from collections.abc import Mapping

# 每种知识元类型的译名相关字段。字段清单只在这里维护一份。
TRANSLATION_FIELD_GROUPS: dict[str, tuple[str, ...]] = {
    "persons": ("name_original", "language_original", "name_zh", "translation_status"),
    "institutions": ("name_original", "name_original_language", "name_zh", "translation_status"),
    "places": (),
    "works": ("title_original", "title_original_language", "title_zh"),
    "publications": ("title_original", "title_original_language", "title_zh"),
    "terms": ("term_original", "term_zh", "academic_translation_status"),
    "procedures": (),
    "events": (),
}

TRANSLATION_INDEX_TYPES = ("persons", "terms", "publications", "works", "institutions")


def is_conditional_field(field: str) -> bool:
    """该字段在卡片里是条件必填项（可构成缺口）。"""
    return field.endswith("_original") or "language" in field


def is_index_only_field(field: str) -> bool:
    """该字段是翻译索引层派生物，不进卡片，永不构成卡片缺口。"""
    return not is_conditional_field(field)


def _split(value: object) -> tuple[int, int] | None:
    if not isinstance(value, str) or "/" not in value:
        return None
    left, right = value.split("/", 1)
    if not left.isdigit() or not right.isdigit():
        return None
    return int(left), int(right)


def _coverage(type_data: Mapping[str, object]) -> Mapping[str, object]:
    raw = type_data.get("coverage")
    return raw if isinstance(raw, Mapping) else {}


def type_is_applicable(type_data: Mapping[str, object]) -> bool:
    """该类型是否「已进入译名登记」。

    只要任一译名字段有已登记值，就认为该类型开始处理译名，条件字段从此计缺口；
    全为 0 时整类判为不适用——这是条件必填字段的正确语义，不是豁免开脱。
    """
    for value in _coverage(type_data).values():
        parts = _split(value)
        if parts and parts[0] > 0:
            return True
    return False


def type_gap(type_data: Mapping[str, object]) -> int:
    """该类型的译名缺口数。只统计条件字段；索引层字段永不构成缺口。"""
    if not type_is_applicable(type_data):
        return 0
    gaps = 0
    for field, value in _coverage(type_data).items():
        if is_index_only_field(str(field)):
            continue
        parts = _split(value)
        if parts is None:
            gaps += 1
            continue
        gaps += max(0, parts[1] - parts[0])
    return gaps


def type_field_gaps(type_data: Mapping[str, object]) -> dict[str, int]:
    """逐字段缺口，供 backlog 生成条目；不适用时返回空字典。"""
    if not type_is_applicable(type_data):
        return {}
    result: dict[str, int] = {}
    for field, value in _coverage(type_data).items():
        if is_index_only_field(str(field)):
            continue
        parts = _split(value)
        gap = 1 if parts is None else max(0, parts[1] - parts[0])
        if gap:
            result[str(field)] = gap
    return result


def translation_gap_count(translation_health: Mapping[str, object]) -> int:
    """全部类型的译名缺口合计。"""
    total = 0
    for type_data in translation_health.values():
        if isinstance(type_data, Mapping):
            total += type_gap(type_data)
    return total


# ── name_en 未知哨兵 ──────────────────────────────────────────────
# `01-domain/fields.md` 1.1 规定：来源确无英文名且不转写时，`name_en` 写「不适用」。
# 它是**未知标记**，不是英文名。任何把 name_en 当检索词、当实体标识、当双语标题
# 依据的消费者，都必须先经过这里判定，否则 10 张卡会共享同一个「名字」。
UNKNOWN_NAME_EN = "不适用"


def _clean(value: object) -> str:
    """去掉 YAML/scalar 读取残留的引号与空白。"""
    return str(value or "").strip().strip('"').strip("'").strip()


def is_unknown_name(value: object) -> bool:
    return _clean(value) == UNKNOWN_NAME_EN


def effective_name_en(value: object) -> str:
    """返回可用的英文名；哨兵值一律视为「无」。"""
    raw = _clean(value)
    return "" if raw == UNKNOWN_NAME_EN else raw
