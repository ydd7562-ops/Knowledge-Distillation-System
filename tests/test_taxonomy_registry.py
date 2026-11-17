import json
import re
import unittest
from pathlib import Path

import yaml

from scripts import audit_repo


BASE = Path(__file__).resolve().parents[1]
REGISTRY = BASE / "01-domain" / "taxonomy-registry.yml"
SEMANTICS = BASE / "01-domain" / "taxonomy-registry.md"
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


if __name__ == "__main__":
    unittest.main()
