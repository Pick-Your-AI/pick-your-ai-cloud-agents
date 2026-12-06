#!/usr/bin/env python3
"""
Unit tests for repository conformance validator.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))

from validate_repository import Validator


class TestValidator(unittest.TestCase):
    def setUp(self):
        self.temp_dir = Path(tempfile.mkdtemp())
        self.repo_root = self.temp_dir / "repo"
        self.repo_root.mkdir()
        self._init_git_repo()

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _init_git_repo(self):
        subprocess.run(["git", "init"], cwd=self.repo_root, capture_output=True)
        subprocess.run(["git", "config", "user.email", "test@test.com"], cwd=self.repo_root, capture_output=True)
        subprocess.run(["git", "config", "user.name", "Test User"], cwd=self.repo_root, capture_output=True)
        (self.repo_root / "README.md").write_text("# Test\n")
        subprocess.run(["git", "add", "."], cwd=self.repo_root, capture_output=True)
        subprocess.run(["git", "commit", "-m", "Initial"], cwd=self.repo_root, capture_output=True)

    def _create_minimal_repo(self):
        (self.repo_root / "AGENTS.md").write_text("# Agents\n")
        (self.repo_root / "CONTRIBUTING.md").write_text("# Contributing\n")
        (self.repo_root / "LICENSE").write_text("MIT\n")
        (self.repo_root / "README.md").write_text("# Test\n\nSee [CONTRIBUTING.md](CONTRIBUTING.md)\n")
        (self.repo_root / "SUPPORT.md").write_text("# Support\n")
        (self.repo_root / "paseo.json").write_text(json.dumps({
            "worktree": {
                "setup": ["echo setup"],
                "teardown": "echo teardown"
            },
            "scripts": {
                "diff-check": {"command": "git diff --check"}
            }
        }))
        github = self.repo_root / ".github"
        github.mkdir()
        (github / "showcase.yml").write_text("""for: test/repo
icon: icon.png
subtitle: "Test"
chips:
  key: ["test"]
  attrs: ["test"]
""")
        (github / "PULL_REQUEST_TEMPLATE.md").write_text("# PR Template\n")
        issue_template = github / "ISSUE_TEMPLATE"
        issue_template.mkdir()
        (issue_template / "question.md").write_text("""---
name: Question
about: A question
title: ''
labels: ''
assignees: ''
---

## Question
""")
        workflows = github / "workflows"
        workflows.mkdir()
        (workflows / "test.yml").write_text("""name: Test
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - run: echo test
""")

    def test_passes_on_valid_repo(self):
        self._create_minimal_repo()
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 0)

    def test_missing_governance_doc_exits_1(self):
        self._create_minimal_repo()
        (self.repo_root / "AGENTS.md").unlink()
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 1)

    def test_invalid_json_exits_2(self):
        self._create_minimal_repo()
        (self.repo_root / "paseo.json").write_text("{ invalid json }")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 2)

    def test_missing_paseo_keys_exits_5(self):
        self._create_minimal_repo()
        (self.repo_root / "paseo.json").write_text('{"worktree": {}, "scripts": {}}')
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 5)

    def test_invalid_yaml_exits_3(self):
        self._create_minimal_repo()
        (self.repo_root / ".github" / "showcase.yml").write_text("invalid: [}")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 3)

    def test_missing_showcase_keys_exits_3(self):
        self._create_minimal_repo()
        (self.repo_root / ".github" / "showcase.yml").write_text("for: test/repo\n")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 3)

    def test_missing_issue_template_exits_4(self):
        self._create_minimal_repo()
        (self.repo_root / ".github" / "ISSUE_TEMPLATE" / "question.md").unlink()
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 4)

    def test_invalid_frontmatter_exits_4(self):
        self._create_minimal_repo()
        (self.repo_root / ".github" / "ISSUE_TEMPLATE" / "question.md").write_text("no frontmatter")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 4)

    def test_empty_pr_template_exits_4(self):
        self._create_minimal_repo()
        (self.repo_root / ".github" / "PULL_REQUEST_TEMPLATE.md").write_text("")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 4)

    def test_git_whitespace_exits_6(self):
        self._create_minimal_repo()
        # Modify an existing tracked file to have trailing whitespace
        bad_file = self.repo_root / "README.md"
        bad_file.write_text("# Test   \n")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 6)

    def test_broken_local_reference_exits_7(self):
        self._create_minimal_repo()
        (self.repo_root / "README.md").write_text("# Test\n\nSee [Missing](missing.md)\n")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 7)

    def test_valid_local_reference_passes(self):
        self._create_minimal_repo()
        (self.repo_root / "README.md").write_text("# Test\n\nSee [CONTRIBUTING](CONTRIBUTING.md)\n")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 0)

    def test_external_links_ignored(self):
        self._create_minimal_repo()
        (self.repo_root / "README.md").write_text("# Test\n\nSee [GitHub](https://github.com)\n")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 0)

    def test_anchor_links_ignored(self):
        self._create_minimal_repo()
        (self.repo_root / "README.md").write_text("# Test\n\nSee [Section](#section)\n")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 0)

    def test_json_output_format(self):
        self._create_minimal_repo()
        validator = Validator(self.repo_root, json_output=True)
        validator.run_all()
        # Capture stdout
        import io
        import contextlib
        f = io.StringIO()
        with contextlib.redirect_stdout(f):
            exit_code = validator.report()
        output = f.getvalue()
        self.assertEqual(exit_code, 0)
        data = json.loads(output)
        self.assertEqual(data["status"], "pass")


class TestFixtures(unittest.TestCase):
    def setUp(self):
        self.temp_dir = Path(tempfile.mkdtemp())
        self.repo_root = self.temp_dir / "repo"
        self.repo_root.mkdir()
        self._init_git_repo()

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

    def _init_git_repo(self):
        subprocess.run(["git", "init"], cwd=self.repo_root, capture_output=True)
        subprocess.run(["git", "config", "user.email", "test@test.com"], cwd=self.repo_root, capture_output=True)
        subprocess.run(["git", "config", "user.name", "Test User"], cwd=self.repo_root, capture_output=True)
        (self.repo_root / "README.md").write_text("# Test\n")
        subprocess.run(["git", "add", "."], cwd=self.repo_root, capture_output=True)
        subprocess.run(["git", "commit", "-m", "Initial"], cwd=self.repo_root, capture_output=True)

    def _create_minimal_repo(self):
        (self.repo_root / "AGENTS.md").write_text("# Agents\n")
        (self.repo_root / "CONTRIBUTING.md").write_text("# Contributing\n")
        (self.repo_root / "LICENSE").write_text("MIT\n")
        (self.repo_root / "README.md").write_text("# Test\n\nSee [CONTRIBUTING.md](CONTRIBUTING.md)\n")
        (self.repo_root / "SUPPORT.md").write_text("# Support\n")
        (self.repo_root / "paseo.json").write_text(json.dumps({
            "worktree": {
                "setup": ["echo setup"],
                "teardown": "echo teardown"
            },
            "scripts": {
                "diff-check": {"command": "git diff --check"}
            }
        }))
        github = self.repo_root / ".github"
        github.mkdir()
        (github / "showcase.yml").write_text("""for: test/repo
icon: icon.png
subtitle: "Test"
chips:
  key: ["test"]
  attrs: ["test"]
""")
        (github / "PULL_REQUEST_TEMPLATE.md").write_text("# PR Template\n")
        issue_template = github / "ISSUE_TEMPLATE"
        issue_template.mkdir()
        (issue_template / "question.md").write_text("""---
name: Question
about: A question
title: ''
labels: ''
assignees: ''
---
""")
        workflows = github / "workflows"
        workflows.mkdir()
        (workflows / "test.yml").write_text("name: Test\non: [push]\njobs:\n  test:\n    runs-on: ubuntu-latest\n    steps:\n      - run: echo test\n")

    def _setup_minimal_except_paseo(self):
        (self.repo_root / "AGENTS.md").write_text("# Agents\n")
        (self.repo_root / "CONTRIBUTING.md").write_text("# Contributing\n")
        (self.repo_root / "LICENSE").write_text("MIT\n")
        (self.repo_root / "README.md").write_text("# Test\n")
        (self.repo_root / "SUPPORT.md").write_text("# Support\n")
        github = self.repo_root / ".github"
        github.mkdir()
        (github / "showcase.yml").write_text("""for: test/repo
icon: icon.png
subtitle: "Test"
chips:
  key: ["test"]
  attrs: ["test"]
""")
        (github / "PULL_REQUEST_TEMPLATE.md").write_text("# PR Template\n")
        issue_template = github / "ISSUE_TEMPLATE"
        issue_template.mkdir()
        (issue_template / "question.md").write_text("""---
name: Question
about: A question
title: ''
labels: ''
assignees: ''
---
""")
        workflows = github / "workflows"
        workflows.mkdir()
        (workflows / "test.yml").write_text("name: Test\non: [push]\njobs:\n  test:\n    runs-on: ubuntu-latest\n    steps:\n      - run: echo test\n")

    def test_valid_paseo_fixture_passes(self):
        self._setup_minimal_except_paseo()
        fixture = Path(__file__).parent / "fixtures" / "valid_paseo.json"
        shutil.copy(fixture, self.repo_root / "paseo.json")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 0)

    def test_invalid_paseo_fixture_fails(self):
        self._setup_minimal_except_paseo()
        fixture = Path(__file__).parent / "fixtures" / "invalid_paseo.json"
        shutil.copy(fixture, self.repo_root / "paseo.json")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 5)

    def test_valid_showcase_fixture_passes(self):
        self._setup_minimal_except_paseo()
        (self.repo_root / "paseo.json").write_text(json.dumps({
            "worktree": {"setup": ["echo"], "teardown": "echo"},
            "scripts": {"diff-check": {"command": "git diff --check"}}
        }))
        fixture = Path(__file__).parent / "fixtures" / "valid_showcase.yml"
        shutil.copy(fixture, self.repo_root / ".github" / "showcase.yml")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 0)

    def test_invalid_showcase_fixture_fails(self):
        self._setup_minimal_except_paseo()
        (self.repo_root / "paseo.json").write_text(json.dumps({
            "worktree": {"setup": ["echo"], "teardown": "echo"},
            "scripts": {"diff-check": {"command": "git diff --check"}}
        }))
        fixture = Path(__file__).parent / "fixtures" / "invalid_showcase.yml"
        shutil.copy(fixture, self.repo_root / ".github" / "showcase.yml")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 3)

    def test_json_root_null_exits_2(self):
        self._create_minimal_repo()
        (self.repo_root / "paseo.json").write_text("null")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 2)

    def test_json_root_array_exits_2(self):
        self._create_minimal_repo()
        (self.repo_root / "paseo.json").write_text("[]")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 2)

    def test_json_root_string_exits_2(self):
        self._create_minimal_repo()
        (self.repo_root / "paseo.json").write_text('"string"')
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 2)

    def test_json_root_number_exits_2(self):
        self._create_minimal_repo()
        (self.repo_root / "paseo.json").write_text("123")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 2)

    def test_json_root_boolean_exits_2(self):
        self._create_minimal_repo()
        (self.repo_root / "paseo.json").write_text("true")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 2)

    def test_yaml_root_null_exits_3(self):
        self._setup_minimal_except_paseo()
        (self.repo_root / "paseo.json").write_text(json.dumps({
            "worktree": {"setup": ["echo"], "teardown": "echo"},
            "scripts": {"diff-check": {"command": "git diff --check"}}
        }))
        (self.repo_root / ".github" / "showcase.yml").write_text("null")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 3)

    def test_yaml_root_array_exits_3(self):
        self._setup_minimal_except_paseo()
        (self.repo_root / "paseo.json").write_text(json.dumps({
            "worktree": {"setup": ["echo"], "teardown": "echo"},
            "scripts": {"diff-check": {"command": "git diff --check"}}
        }))
        (self.repo_root / ".github" / "showcase.yml").write_text("- item1\n- item2")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 3)

    def test_yaml_root_string_exits_3(self):
        self._setup_minimal_except_paseo()
        (self.repo_root / "paseo.json").write_text(json.dumps({
            "worktree": {"setup": ["echo"], "teardown": "echo"},
            "scripts": {"diff-check": {"command": "git diff --check"}}
        }))
        (self.repo_root / ".github" / "showcase.yml").write_text("string")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 3)

    def test_workflow_yaml_root_non_dict_exits_3(self):
        self._setup_minimal_except_paseo()
        (self.repo_root / "paseo.json").write_text(json.dumps({
            "worktree": {"setup": ["echo"], "teardown": "echo"},
            "scripts": {"diff-check": {"command": "git diff --check"}}
        }))
        (self.repo_root / ".github" / "workflows" / "test.yml").write_text("- step1\n- step2")
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 3)

    def test_paseo_worktree_non_dict_exits_5(self):
        self._create_minimal_repo()
        (self.repo_root / "paseo.json").write_text(json.dumps({
            "worktree": "string",
            "scripts": {"diff-check": {"command": "git diff --check"}}
        }))
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 5)

    def test_paseo_worktree_array_exits_5(self):
        self._create_minimal_repo()
        (self.repo_root / "paseo.json").write_text(json.dumps({
            "worktree": [],
            "scripts": {"diff-check": {"command": "git diff --check"}}
        }))
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 5)

    def test_paseo_scripts_non_dict_exits_5(self):
        self._create_minimal_repo()
        (self.repo_root / "paseo.json").write_text(json.dumps({
            "worktree": {"setup": ["echo"], "teardown": "echo"},
            "scripts": "string"
        }))
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 5)

    def test_paseo_diff_check_non_dict_exits_5(self):
        self._create_minimal_repo()
        (self.repo_root / "paseo.json").write_text(json.dumps({
            "worktree": {"setup": ["echo"], "teardown": "echo"},
            "scripts": {"diff-check": "string"}
        }))
        validator = Validator(self.repo_root)
        validator.run_all()
        self.assertEqual(validator.report(), 5)


if __name__ == "__main__":
    unittest.main(verbosity=2)