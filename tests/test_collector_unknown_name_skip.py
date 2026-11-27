import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import verify_collect_wikidata  # noqa: E402
from _evidence_policy import BLOCKING_REASONS, SKIPPED_UNKNOWN_NAME  # noqa: E402


CARD = """---
title: "{title}"
name_en: "{name_en}"
type: {type}
sub_type: {sub_type}
sources:
  - citation: "测试来源"
    location: "L1"
    evidence_ref:
      doc_id: "test-doc"
      source_file: "02-sources/test-doc/working-copy.md"
created: 2026-11-27
---

## 描述

测试占位。（e01）
"""


class CollectorUnknownNameSkipTests(unittest.TestCase):
    def _write(self, root: Path, rel: str, name_en: str) -> Path:
        path = root / "04-knowledge" / "units" / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            CARD.format(title="测试（显示名）", name_en=name_en, type="term", sub_type="classification"),
            encoding="utf-8",
        )
        return path

    def test_sentinel_blocking_reason_is_registered(self):
        self.assertIn(SKIPPED_UNKNOWN_NAME, BLOCKING_REASONS)
        self.assertNotEqual(SKIPPED_UNKNOWN_NAME, "no_search_results")

    def test_sentinel_card_skips_without_network(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            unit = self._write(root, "terms/sentinel.md", "不适用")

            def boom(*args, **kwargs):
                raise AssertionError("network must not be called for the sentinel value")

            with patch.object(verify_collect_wikidata, "BASE", root), \
                    patch.object(verify_collect_wikidata, "search_wikidata", boom):
                record = verify_collect_wikidata.collect_one(unit)

        self.assertIsNotNone(record, "哨兵值必须返回记录，不能返回 None")
        self.assertEqual(record["blocking_reason"], SKIPPED_UNKNOWN_NAME)
        self.assertEqual(record["ku_path"], "04-knowledge/units/terms/sentinel.md")

    def test_effective_name_still_takes_the_search_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            unit = self._write(root, "terms/named.md", "Named Object")
            seen = []

            def fake_search(query, lang="en"):
                seen.append(query)
                return []

            with patch.object(verify_collect_wikidata, "BASE", root), \
                    patch.object(verify_collect_wikidata, "search_wikidata", fake_search):
                record = verify_collect_wikidata.collect_one(unit)

        self.assertEqual(seen, ["Named Object"])
        self.assertEqual(record["blocking_reason"], "no_search_results")


if __name__ == "__main__":
    unittest.main()
