import re
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from generate_governance_backlog import load_deferred_items  # noqa: E402


YML = ROOT / "06-runtime" / "governance" / "deferred-items.yml"
LOG = ROOT / "06-runtime" / "governance" / "system-upgrade-log.md"
SECTION = "### 5 · 七条遗留正式定性"


def log_rows() -> list[list[str]]:
    text = LOG.read_text(encoding="utf-8")
    start = text.index(SECTION)
    tail = text[start:]
    end = tail.find("\n## ", 1)
    if end != -1:
        tail = tail[:end]
    rows = []
    for line in tail.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 6 or not cells[0].isdigit():
            continue
        rows.append(cells)
    return rows


class DeferredItemsSingleSourceTests(unittest.TestCase):
    def test_statuses_match_declared_vocabulary(self):
        data = yaml.safe_load(YML.read_text(encoding="utf-8")) or {}
        allowed = set(data.get("statuses") or [])
        owners = set(data.get("owners") or [])
        self.assertTrue(allowed and owners)
        for item in data.get("items") or []:
            self.assertIn(item["status"], allowed, item["id"])
            self.assertIn(item["owner"], owners, item["id"])

    def test_loader_returns_the_declared_items(self):
        items = load_deferred_items()
        self.assertEqual(len(items), 7)
        self.assertEqual(len({item["id"] for item in items}), 7)

    def test_human_table_and_machine_source_do_not_diverge(self):
        items = load_deferred_items()
        rows = log_rows()
        self.assertEqual(len(rows), len(items), "主表行数与机读来源条目数不一致")
        for cells, item in zip(rows, items):
            expected_status = item["status"]
            if item.get("status_note"):
                expected_status = f"{expected_status}（{item['status_note']}）"
            self.assertEqual(cells[2], expected_status, f"{item['id']} 的状态与主表不一致")
            expected_owner = item["owner"]
            if item.get("owner_note"):
                expected_owner = f"{expected_owner}（{item['owner_note']}）"
            self.assertEqual(cells[5], expected_owner, f"{item['id']} 的归属阶段与主表不一致")
            self.assertEqual(cells[1], item["log_label"], f"{item['id']} 的条目名与主表不一致")


if __name__ == "__main__":
    unittest.main()
