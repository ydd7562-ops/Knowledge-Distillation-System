"""R1–R9 实测分布：表格与分布行必须同源一致。

第二轮曾出现「表格是 6 已实测 / 3 待语料，文字却写 5 / 4」的口径分裂。
本测试从表格解析出实际计数，再与分布行比对——任何一边改了而另一边没改即红。
期望值不硬编码，全部由解析得出。
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REVIEW = ROOT / "04-knowledge" / "structure" / "taxonomy" / "type-boundary-review.md"

ROW = re.compile(r"^(R[1-9])\b")
DIST = re.compile(r"分布：已实测\s*(\d+)\s*条（其中\s*(\d+)\s*条单侧）/ 待语料\s*(\d+)\s*条")


def rows_by_round(text: str) -> dict[int, list[str]]:
    """返回 {轮次序号: [该轮 R1–R9 表格的状态列]}。"""
    rounds: dict[int, list[str]] = {}
    current = 0
    for line in text.splitlines():
        if line.startswith("# 第二轮审查"):
            current = 2
            continue
        if line.startswith("# 第三轮审查"):
            current = 3
            continue
        if not current or not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not cells or not ROW.match(cells[0]):
            continue
        status = cells[1]
        rounds.setdefault(current, []).append(status)
    return rounds


def distribution(text: str, round_no: int) -> tuple[int, int, int] | None:
    """取某一轮段落里的分布行数字 (已实测, 单侧, 待语料)。"""
    marker = f"# 第{'二' if round_no == 2 else '三'}轮审查"
    start = text.find(marker)
    if start == -1:
        return None
    end = text.find("\n# ", start + 1)
    m = DIST.search(text[start:end] if end != -1 else text[start:])
    if not m:
        return None
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


class BoundaryReviewRoundCountTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = REVIEW.read_text(encoding="utf-8")
        cls.rounds = rows_by_round(cls.text)

    def _check(self, round_no: int):
        statuses = self.rounds.get(round_no) or []
        self.assertEqual(len(statuses), 9, f"第 {round_no} 轮 R1–R9 应有 9 行")
        pending = sum(1 for s in statuses if "待语料" in s)
        tested = len(statuses) - pending
        single = sum(1 for s in statuses if "单侧" in s)
        expected = distribution(self.text, round_no)
        self.assertIsNotNone(expected, f"第 {round_no} 轮缺少分布行")
        self.assertEqual(
            (tested, single, pending), expected,
            f"第 {round_no} 轮表格计数与分布行不一致：表格 {tested}/{single}/{pending}，分布行 {expected}",
        )

    def test_second_round_table_matches_distribution(self):
        self._check(2)
        self.assertEqual(distribution(self.text, 2), (6, 4, 3))

    def test_third_round_table_matches_distribution(self):
        self._check(3)


if __name__ == "__main__":
    unittest.main()
