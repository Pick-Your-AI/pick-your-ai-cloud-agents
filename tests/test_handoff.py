"""Provisional agent-platform handoff: structure, element separation and research pinning.

Set PYA_RESEARCH_CHECKOUT to a pick-your-ai-research checkout that contains the pinned
commit to run the research cross-checks; they read git objects only.
"""
from copy import deepcopy
import os
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_handoff import FIXTURES, load, record_errors  # noqa: E402

RECORDS = {path.name: load(path) for path in sorted(FIXTURES.glob("*.json"))}


class HandoffShapeTests(unittest.TestCase):
    def test_fixtures_are_valid_provisional_and_withheld(self):
        self.assertEqual(set(RECORDS), {"google-adk.provisional.json", "openai-agents.provisional.json"})
        for name, record in RECORDS.items():
            with self.subTest(name=name):
                self.assertEqual(record_errors(record), [])
                self.assertEqual((record["decision_status"], record["publication_state"]), ("provisional", "withheld"))

    def test_roles_keep_platform_framework_runtime_and_offerings_apart(self):
        roles = {name: {e["role"] for e in r["elements"]} for name, r in RECORDS.items()}
        self.assertLessEqual({"sdk_framework", "session_store", "model_offering"},
                             roles["openai-agents.provisional.json"] & roles["google-adk.provisional.json"])
        self.assertIn("managed_runtime", roles["google-adk.provisional.json"])
        self.assertIn("compute_infrastructure",
                      roles["google-adk.provisional.json"])
        google_roles = {e["element_id"]: e["role"] for e in RECORDS["google-adk.provisional.json"]["elements"]}
        self.assertEqual(google_roles["google.agent-runtime"], "managed_runtime")
        self.assertEqual(google_roles["google.gke"], "compute_infrastructure")
        self.assertNotIn("vendor_platform",
                         roles["openai-agents.provisional.json"] |
                         roles["google-adk.provisional.json"])
        self.assertNotIn("managed_runtime", roles["openai-agents.provisional.json"],
                         "no OpenAI-operated runtime is evidenced")
        self.assertIn("hosted_tool", roles["openai-agents.provisional.json"])

    def test_rejects_unevidenced_or_overclaimed_elements(self):
        base = RECORDS["openai-agents.provisional.json"]
        cases = []
        record = deepcopy(base); record["elements"][1]["evidence"] = []; cases.append(("no evidence", record))
        record = deepcopy(base); record["elements"][-1]["research_catalog_ref"] = base["elements"][1]["research_catalog_ref"]
        cases.append(("unknown with catalog ref", record))
        record = deepcopy(base); del record["elements"][-1]["unknown_reason"]; cases.append(("unknown without reason", record))
        record = deepcopy(base); record["publication_state"] = "published"; cases.append(("published", record))
        record = deepcopy(base); record["elements"].append(deepcopy(base["elements"][0])); cases.append(("duplicate", record))
        record = deepcopy(base); record["elements"][0]["role"] = "orchestrator"; cases.append(("unlisted role", record))
        record = deepcopy(base); record["elements"][1]["evidence"][0].pop("register_id"); cases.append(("register id", record))
        for label, record in cases:
            with self.subTest(case=label):
                self.assertTrue(record_errors(record))

    def test_offline_rejects_catalog_provenance_without_catalog_ref(self):
        record = deepcopy(RECORDS["openai-agents.provisional.json"])
        session = next(
            e for e in record["elements"]
            if e["element_id"] == "openai.agents-sdk-python.sqlalchemy-session"
        )
        self.assertTrue(any(i["basis"] == "research_catalog_provenance" for i in session["evidence"]))
        session["research_catalog_ref"] = None
        errors = record_errors(record)
        self.assertEqual(
            errors,
            ["openai.agents-sdk-python.sqlalchemy-session: catalog provenance evidence needs a catalog ref"],
        )

    def test_register_uri_check_rejects_partial_url_prefix(self):
        import hashlib
        import subprocess
        import tempfile
        from validate_handoff import _research_errors, _row_uris

        row = "| A42 | Google ADK | `https://pypi.org/pypi/google-adk/json` |"
        self.assertEqual(_row_uris(row), {"https://pypi.org/pypi/google-adk/json"})
        self.assertNotIn("https://pypi.org/pypi/google-adk", _row_uris(row))

        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp)
            def git(*args):
                return subprocess.check_output(["git", *args], cwd=repo, text=True).strip()
            git("init", "-b", "main")
            git("config", "user.name", "Test")
            git("config", "user.email", "test@example.com")
            basis_rel = "research/T4-agents-integrations/agent-framework.md"
            (repo / basis_rel).parent.mkdir(parents=True)
            basis_bytes = (row + "\n").encode()
            (repo / basis_rel).write_bytes(basis_bytes)
            git("add", basis_rel)
            git("commit", "-m", "basis")
            sha = git("rev-parse", "HEAD")

            rec = deepcopy(RECORDS["google-adk.provisional.json"])
            rec["research_basis"] = {
                "repository": "Pick-Your-AI/pick-your-ai-research",
                "commit": sha,
                "path": basis_rel,
                "sha256": hashlib.sha256(basis_bytes).hexdigest(),
            }
            el = deepcopy(rec["elements"][0])
            el["research_catalog_ref"] = None
            el["evidence"] = [{"basis": "research_register", "register_id": "A42",
                               "source_uri": "https://pypi.org/pypi/google-adk/json"}]
            rec["elements"] = [el]
            self.assertEqual(_research_errors(rec, repo), [])

            bad = deepcopy(rec)
            bad["elements"][0]["evidence"][0]["source_uri"] = "https://pypi.org/pypi/google-adk"
            errs = _research_errors(bad, repo)
            self.assertEqual(len(errs), 1)
            self.assertIn("not in register A42", errs[0])


@unittest.skipUnless(os.environ.get("PYA_RESEARCH_CHECKOUT"), "set PYA_RESEARCH_CHECKOUT for pinned research checks")
class PinnedResearchTests(unittest.TestCase):
    def test_named_sdk_release_must_match_its_pinned_catalog_proposal(self):
        research = os.environ["PYA_RESEARCH_CHECKOUT"]
        record = deepcopy(RECORDS["google-adk.provisional.json"])
        sdk = next(e for e in record["elements"] if e["role"] == "sdk_framework")
        sdk["version"] = "different-release"
        self.assertTrue(any("version" in e and sdk["element_id"] in e for e in record_errors(record, research)))
        sdk["version"] = None  # unspecified is not a contradictory release claim
        self.assertEqual(record_errors(record, research), [])

    def test_every_citation_and_catalog_ref_matches_the_pinned_research_commit(self):
        research = os.environ["PYA_RESEARCH_CHECKOUT"]
        for name, record in RECORDS.items():
            with self.subTest(name=name):
                self.assertEqual(record_errors(record, research), [])
        broken = deepcopy(RECORDS["google-adk.provisional.json"])
        sdk = next(e for e in broken["elements"] if e["element_id"] == "google.adk-python")
        sdk["evidence"][0]["register_id"] = "A47"
        sdk["research_catalog_ref"]["kind"] = "tool"
        errors = record_errors(broken, research)
        self.assertTrue(any("not in register A47" in e for e in errors))
        self.assertTrue(any("id/kind" in e for e in errors))

if __name__ == "__main__":
    unittest.main()
