"""Run the project test suite in a disposable copy with generic structural fixtures.

The framework ships with an uninstantiated domain template. This runner copies
the project into a temporary directory, adds one neutral domain/dimension/theme/
topic/KU fixture, and runs the unchanged tests there. It does not mock
implementation functions, alter assertions or seed real knowledge.
"""
from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


EXCLUDED_DIRS = {".git", ".venv", ".tmp", "__pycache__", ".pytest_cache", "_optional-skills", "_optional-scripts"}
EXCLUDED_FILES = {"workflow-copy-manifest.json"}

FIXTURES = {
    "04-knowledge/structure/domains/example-domain.md": (
        "---\nnode_type: domain\ndomain_id: example-domain\ntitle: Example Domain\n---\n"
        "# Example Domain\n\nSynthetic portable-test fixture only.\n"
    ),
    "04-knowledge/structure/dimensions/example-dimension.md": (
        "---\nnode_type: dimension\ndimension_id: example-dimension\ntitle: Example Dimension\n---\n"
        "# Example Dimension\n\nSynthetic portable-test fixture only.\n"
    ),
    "04-knowledge/structure/themes/example-theme.md": (
        "---\nnode_type: theme\ntheme_code: T.1\ntitle: Example Theme\n"
        "primary_dimension: example-dimension\n---\n"
        "# Example Theme\n\nSynthetic portable-test fixture only.\n"
    ),
    "04-knowledge/structure/topics/example-topic.md": (
        "---\nnode_type: topic\ntitle: Example Topic\nprimary_theme: T.1\n---\n"
        "# Example Topic\n\nSynthetic portable-test fixture only.\n"
    ),
    "04-knowledge/units/terms/example-term.md": (
        "---\ntitle: Example Term\ntype: term\nprimary_domain: example-domain\n"
        "primary_dimension: example-dimension\nprimary_theme: T.1\n"
        "topic_memberships:\n  - topic: topics/example-topic.md\n"
        "    role: term_anchor\n    primary: true\n"
        "confidence: medium\nconsensus: tentative\nsource_count: 0\n"
        "sources: []\nrelations: []\n---\n"
        "## Description\n\nSynthetic portable-test fixture only.\n"
    ),
}


def copy_project(root: Path, sandbox: Path) -> None:
    for source in root.rglob("*"):
        relative = source.relative_to(root)
        if any(part in EXCLUDED_DIRS for part in relative.parts):
            continue
        if relative.name in EXCLUDED_FILES:
            continue
        if source.is_dir():
            continue
        destination = sandbox / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
    with tempfile.TemporaryDirectory(prefix="my-agent-tests-") as temp:
        sandbox = Path(temp)
        copy_project(root, sandbox)
        for relative, body in FIXTURES.items():
            destination = sandbox / relative
            if destination.exists():
                raise ValueError("Fixture would overwrite project content: " + relative)
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(body, encoding="utf-8")
        print(
            f"Running the unchanged tests with {len(FIXTURES)} synthetic fixtures in a disposable directory.",
            flush=True,
        )
        return subprocess.run(
            [sys.executable, "-B", "-m", "pytest", "tests", "-p", "no:cacheprovider"],
            cwd=sandbox,
            env=env,
        ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
