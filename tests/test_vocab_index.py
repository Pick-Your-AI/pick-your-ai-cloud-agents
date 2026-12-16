"""Checks that INDEX.md resolves locally and covers every tracked repository file."""

from __future__ import annotations

import fnmatch
import posixpath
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


def extract_local_link_targets(text: str) -> list[str]:
    """Return normalized local targets from Markdown [label](target) links."""
    targets: list[str] = []
    for match in LINK_RE.finditer(text):
        raw = match.group(1)
        if raw.startswith(("http://", "https://")):
            continue
        targets.append(posixpath.normpath(raw))
    return targets


def check_index_coverage(index_text: str, tracked_files: list[str]) -> list[str]:
    """Return tracked files missing from INDEX.md Markdown link targets and not excluded."""
    linked_targets = set(extract_local_link_targets(index_text))
    missing: list[str] = []
    for path in tracked_files:
        if path == "INDEX.md":
            continue
        if any(fnmatch.fnmatch(path, pat) for pat in NOT_INDEXED):
            continue
        if posixpath.normpath(path) not in linked_targets:
            missing.append(path)
    return missing


class VocabIndexTests(unittest.TestCase):
    def test_index_links_resolve_locally(self) -> None:
        text = INDEX.read_text(encoding="utf-8")
        links = extract_local_link_targets(text)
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
        missing = check_index_coverage(text, tracked)
        self.assertEqual(missing, [], f"unindexed tracked files: {missing}")

    def test_plain_prose_parenthesized_path_does_not_satisfy_coverage(self) -> None:
        index_text = "See (invented.md) in prose, and [README.md](README.md).\n"
        missing = check_index_coverage(index_text, ["README.md", "invented.md"])
        self.assertEqual(missing, ["invented.md"])


if __name__ == "__main__":
    unittest.main()
