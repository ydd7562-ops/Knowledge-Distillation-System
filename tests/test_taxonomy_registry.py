import json
import re
import unittest
from pathlib import Path

import yaml

from scripts import audit_repo


BASE = Path(__file__).resolve().parents[1]
REGISTRY = BASE / "01-domain" / "taxonomy-registry.yml"
SEMANTICS = BASE / "01-domain" / "taxonomy-registry.md"
POOL = BASE / "04-knowledge" / "structure" / "taxonomy" / "other-pool.yml"
TAXONOMY_DOC = (
    BASE
    / ".agents"
    / "skills"
    / "01-intake"
    / "ingest"
    / "references"
    / "taxonomy.md"
)


class TaxonomyRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
        cls.types = cls.registry["types"]

    def test_registry_covers_all_audited_types_and_directories(self):
        expected = {
            value
            for value in audit_repo.TYPE_DIR_MAP.values()
            if not value.startswith("[DEPRECATED]")
        }
        self.assertEqual(set(self.types), expected)
        for name, entry in self.types.items():
            self.assertTrue(entry["role"], name)
            self.assertIsInstance(entry["sub_types"], list, name)
            directory = BASE / "04-knowledge" / "units" / entry["directory"]
            self.assertTrue(directory.is_dir(), name)
            self.assertEqual(audit_repo.TYPE_DIR_MAP.get(entry["directory"]), name)

    def test_sub_type_values_are_unique_and_snake_case(self):
        for name, entry in self.types.items():
            values = entry["sub_types"]
            self.assertEqual(len(values), len(set(values)), name)
            for value in values:
                self.assertRegex(value, r"^[a-z][a-z0-9_]*$", name)

    def test_structure_nodes_match_audited_directories(self):
        nodes = self.registry["structure_nodes"]
        self.assertEqual(
            {entry["directory"] for entry in nodes.values()},
            set(audit_repo.STRUCTURE_DIRS),
        )
        for node, entry in nodes.items():
            directory = BASE / "04-knowledge" / "structure" / entry["directory"]
            self.assertTrue(directory.is_dir(), node)

    def test_deprecated_types_cover_audited_deprecated_directories(self):
        audited = {
            value.replace("[DEPRECATED] ", "")
            for value in audit_repo.TYPE_DIR_MAP.values()
            if value.startswith("[DEPRECATED]")
        }
        self.assertTrue(audited <= set(self.registry["deprecated_types"]))
        for targets in self.registry["deprecated_types"].values():
            self.assertTrue(targets)

    def test_taxonomy_doc_does_not_duplicate_type_tables_or_enums(self):
        text = TAXONOMY_DOC.read_text(encoding="utf-8")
        self.assertNotIn("## 类型总览", text)
        self.assertNotIn("### 废弃类型映射", text)
        self.assertIsNone(re.search(r"(?m)^sub_type:\s*\S", text))
        self.assertIn("taxonomy-registry.yml", text)

    def test_semantics_doc_points_to_machine_source(self):
        text = SEMANTICS.read_text(encoding="utf-8")
        self.assertIn("taxonomy-registry.yml", text)
        self.assertNotIn("| `persons/` | `person` |", text)

    def test_migration_map_is_parseable(self):
        path = BASE / "06-runtime" / "governance" / "taxonomy-migration-map.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertIn("status", data)
        self.assertIsInstance(data.get("entries"), list)


class OtherPoolTests(unittest.TestCase):
    """类型层待定池不是第 13 类，也不是任何类型的 sub_type。"""

    @classmethod
    def setUpClass(cls):
        cls.registry = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
        cls.pool = yaml.safe_load(POOL.read_text(encoding="utf-8"))
        cls.type_names = set(cls.registry["types"])

    def test_pool_lives_outside_unit_directories(self):
        self.assertEqual(POOL.parent, BASE / "04-knowledge" / "structure" / "taxonomy")
        self.assertNotIn(BASE / "04-knowledge" / "units", POOL.parents)
        for forbidden in ("other", "others", "other_pool", "other-pool", "pool"):
            self.assertFalse(
                (BASE / "04-knowledge" / "units" / forbidden).is_dir(),
                f"04-knowledge/units/{forbidden}/ 会让待定池变成第 13 类",
            )

    def test_pool_is_not_a_registered_type_or_sub_type(self):
        self.assertNotIn("other_pool", self.type_names)
        self.assertNotIn("other-pool", self.type_names)
        for entry in self.registry["types"].values():
            self.assertNotIn("other_pool", entry["sub_types"])

    def test_threshold_and_verdicts_are_declared(self):
        threshold = self.pool["threshold"]
        self.assertGreaterEqual(int(threshold["same_kind_min"]), 1)
        self.assertGreaterEqual(int(threshold["independent_sources_min"]), 1)
        self.assertEqual(
            set(self.pool["verdicts"]),
            {"new_type", "new_sub_type", "merge_into_existing", "stay_in_pool"},
        )
        self.assertEqual(self.pool["pending_verdict"], "undecided")

    def test_entries_are_complete_and_never_registered_type_names(self):
        seen_ids = set()
        for entry in self.pool["entries"]:
            for field in (
                "id", "date", "label", "summary", "proposed_kind",
                "sources", "rejected_types", "verdict", "verdict_reason",
            ):
                self.assertIn(field, entry, entry.get("id"))
            self.assertNotIn(entry["id"], seen_ids, "入池 id 不得复用")
            seen_ids.add(entry["id"])
            self.assertNotIn(entry["proposed_kind"], self.type_names)
            self.assertTrue(entry["sources"], entry["id"])
            self.assertTrue(entry["rejected_types"], entry["id"])
            self.assertIn(
                entry["verdict"],
                set(self.pool["verdicts"]) | {self.pool["pending_verdict"]},
                entry["id"],
            )
            if entry["verdict"] != self.pool["pending_verdict"]:
                self.assertTrue(entry["verdict_reason"].strip(), entry["id"])


if __name__ == "__main__":
    unittest.main()
