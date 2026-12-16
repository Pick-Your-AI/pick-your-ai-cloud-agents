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
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")


def strip_inline_code(line: str) -> str:
    """Remove CommonMark inline code spans using matching backtick run lengths."""
    out: list[str] = []
    i = 0
    n = len(line)
    while i < n:
        if line[i] != "`":
            out.append(line[i])
            i += 1
            continue
        run_len = 1
        while i + run_len < n and line[i + run_len] == "`":
            run_len += 1
        j = i + run_len
        matched_end = -1
        while j < n:
            if line[j] != "`":
                j += 1
                continue
            close_len = 1
            while j + close_len < n and line[j + close_len] == "`":
                close_len += 1
            if close_len == run_len:
                matched_end = j + close_len
                break
            j += close_len
        if matched_end != -1:
            i = matched_end
        else:
            out.append(line[i : i + run_len])
            i += run_len
    return "".join(out)


def unfenced_blocks(text: str) -> list[str]:
    """Return prose blocks outside Markdown fenced code blocks."""
    blocks: list[str] = []
    current: list[str] = []
    fence_char = ""
    fence_len = 0
    for line in text.splitlines():
        m = FENCE_RE.match(line)
        if m:
            marker = m.group(1)
            if not fence_char:
                if current:
                    blocks.append("\n".join(current))
                    current = []
                fence_char = marker[0]
                fence_len = len(marker)
                continue
            if marker[0] == fence_char and len(marker) >= fence_len and line.strip() == marker:
                fence_char = ""
                fence_len = 0
                continue
        if fence_char:
            continue
        if not line.strip():
            if current:
                blocks.append("\n".join(current))
                current = []
        else:
            current.append(line)
    if current:
        blocks.append("\n".join(current))
    return blocks


def extract_local_link_targets(text: str) -> list[str]:
    """Return normalized local targets from Markdown [label](target) links outside code."""
    targets: list[str] = []
    for block in unfenced_blocks(text):
        cleaned = strip_inline_code(block)
        for match in LINK_RE.finditer(cleaned):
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

    def test_inline_code_and_fenced_links_do_not_satisfy_coverage(self) -> None:
        index_text = (
            "Example `[invented.md](invented.md)` and ``[invented2.md](invented2.md)`` "
            "plus [README.md](README.md).\n"
            "```markdown\n"
            "[invented3.md](invented3.md)\n"
            "```\n"
        )
        missing = check_index_coverage(
            index_text,
            ["README.md", "invented.md", "invented2.md", "invented3.md"],
        )
        self.assertEqual(missing, ["invented.md", "invented2.md", "invented3.md"])

    def test_multiline_inline_code_span_does_not_satisfy_coverage(self) -> None:
        index_text = (
            "Example `see\n[invented4.md](invented4.md)` and ``also\n"
            "[invented5.md](invented5.md)``\n"
            "plus [README.md](README.md).\n"
        )
        missing = check_index_coverage(
            index_text,
            ["README.md", "invented4.md", "invented5.md"],
        )
        self.assertEqual(missing, ["invented4.md", "invented5.md"])


if __name__ == "__main__":
    unittest.main()
