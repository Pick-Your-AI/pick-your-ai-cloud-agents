"""Checks that INDEX.md resolves locally and covers every tracked repository file."""

from __future__ import annotations

import fnmatch
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "INDEX.md"

NOT_INDEXED = {
    "*.png": "raster image assets carry no vocabulary terms",
    "docs/images/card.svg": "generated repository card; provenance is indexed via docs/images/.showcase.json",
    "tests/*": "repository validation and index tests, not domain vocabulary sources",
}

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)#\s]+)")


class VocabIndexTests(unittest.TestCase):
    def test_index_links_resolve_locally(self) -> None:
        text = INDEX.read_text(encoding="utf-8")
        links = [
            match.group(1)
            for match in LINK_RE.finditer(text)
            if not match.group(1).startswith(("http://", "https://"))
        ]
        self.assertGreater(len(links), 0)
        for rel in links:
            target = (ROOT / rel).resolve()
            self.assertTrue(target.is_relative_to(ROOT), f"escaping link: {rel}")
            self.assertTrue(target.exists(), f"missing INDEX.md target: {rel}")

    def test_tracked_files_are_indexed_or_excluded(self) -> None:
        text = INDEX.read_text(encoding="utf-8")
        tracked = subprocess.check_output(
            ["git", "-C", str(ROOT), "ls-files"],
            text=True,
        ).splitlines()
        missing = []
        for path in tracked:
            if path == "INDEX.md":
                continue
            if any(fnmatch.fnmatch(path, pat) for pat in NOT_INDEXED):
                continue
            if f"({path})" not in text and f"({path}#" not in text:
                missing.append(path)
        self.assertEqual(missing, [], f"unindexed tracked files: {missing}")


if __name__ == "__main__":
    unittest.main()
