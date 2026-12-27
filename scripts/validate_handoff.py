#!/usr/bin/env python3
"""Validate provisional agent-platform handoff fixtures offline.

Structural checks need only ``jsonschema``. With ``--research <checkout>`` the script also
reads the pinned research commit with ``git show`` and checks the basis document hash,
every cited register ID and every referenced catalog proposal (path, id, kind, sha256).
It never fetches a URL, installs a package or calls a provider.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "handoff" / "agent-platform-record.schema.json"
FIXTURES = ROOT / "handoff" / "fixtures"


def _unique(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError(f"duplicate JSON key {key!r}")
        out[key] = value
    return out


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=_unique)


def record_errors(record, research=None):
    from jsonschema import Draft202012Validator
    errors = [f"{'/'.join(map(str, e.absolute_path)) or '$'}: {e.message}"
              for e in Draft202012Validator(load(SCHEMA)).iter_errors(record)]
    if errors:
        return errors
    ids = [e["element_id"] for e in record["elements"]]
    if len(ids) != len(set(ids)):
        errors.append("duplicate element_id")
    for element in record["elements"]:
        if (not element["research_catalog_ref"]
                and any(i["basis"] == "research_catalog_provenance" for i in element["evidence"])):
            errors.append(f"{element['element_id']}: catalog provenance evidence needs a catalog ref")
    if research is not None:
        errors += _research_errors(record, Path(research))
    return errors


def _show(research, commit, path):
    return subprocess.run(["git", "-C", str(research), "show", f"{commit}:{path}"],
                          check=True, capture_output=True).stdout


def _research_errors(record, research):
    basis = record["research_basis"]
    errors = []
    text = _show(research, basis["commit"], basis["path"])
    if hashlib.sha256(text).hexdigest() != basis["sha256"]:
        errors.append(f"{basis['path']} sha256 differs at {basis['commit']}")
    decoded = text.decode("utf-8")
    registers = set(re.findall(r"^\| ([A-Z]+-?[A-Z]*[0-9]+) \|", decoded, re.M))
    for element in record["elements"]:
        for item in element["evidence"]:
            if item["basis"] == "research_register":
                if item["register_id"] not in registers:
                    errors.append(f"{element['element_id']}: register {item['register_id']} not in basis document")
                elif item["source_uri"] not in _row_uris(_register_row(decoded, item["register_id"])):
                    errors.append(f"{element['element_id']}: {item['source_uri']} not in register {item['register_id']}")
        ref = element["research_catalog_ref"]
        if ref:
            raw = _show(research, basis["commit"], ref["path"])
            proposal = json.loads(raw)
            if hashlib.sha256(raw).hexdigest() != ref["sha256"]:
                errors.append(f"{element['element_id']}: {ref['path']} sha256 differs")
            if (proposal.get("id"), proposal.get("kind")) != (ref["id"], ref["kind"]):
                errors.append(f"{element['element_id']}: catalog ref id/kind does not match {ref['path']}")
            if (element["role"] == "sdk_framework" and element["version"] is not None
                    and element["version"] != proposal.get("version")):
                errors.append(f"{element['element_id']}: SDK version does not match {ref['path']}")
            uris = {p.get("source_uri") for p in proposal.get("provenance", [])}
            for item in element["evidence"]:
                if item["basis"] == "research_catalog_provenance" and item["source_uri"] not in uris:
                    errors.append(f"{element['element_id']}: {item['source_uri']} not in {ref['path']} provenance")
    return errors


def _register_row(text, register_id):
    for line in text.splitlines():
        if line.startswith(f"| {register_id} |"):
            return line
    return ""


def _row_uris(row):
    return {uri.rstrip(".,;:") for uri in re.findall(r"https?://[^\s<>()|`\"']+", row)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--research", help="local pick-your-ai-research checkout containing the pinned commit")
    args = parser.parse_args(argv)
    failures = 0
    for path in sorted(FIXTURES.glob("*.json")):
        errors = record_errors(load(path), args.research)
        failures += bool(errors)
        for error in errors:
            print(f"{path.relative_to(ROOT).as_posix()}: {error}")
    count = len(list(FIXTURES.glob("*.json")))
    scope = "schema, identity and pinned research cross-checks" if args.research else "schema and identity checks"
    print(f"{'FAIL' if failures else 'PASS'}: {count} provisional fixtures, {scope}; no acceptance or publication.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
