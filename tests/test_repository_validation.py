#!/usr/bin/env python3
"""
Unit tests for repository conformance validator.
"""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))

from validate_repository import Validator, _load_paseo_json


def _init_git_repo(repo_root):
    subprocess.run(["git", "init"], cwd=repo_root, capture_output=True, check=True)
    (repo_root / "README.md").write_text("# Test\n")
    subprocess.run(["git", "add", "--", "README.md"], cwd=repo_root, capture_output=True, check=True)
    subprocess.run(
        ["git", "-c", "user.email=test@example.com", "-c", "user.name=Test User",
         "-c", "commit.gpgsign=false", "commit", "-m", "Initial"],
        cwd=repo_root,
        capture_output=True,
        check=True,
    )


class TestValidator(unittest.TestCase):
    def setUp(self):
        self.temp_dir = Path(tempfile.mkdtemp())
        self.repo_root = self.temp_dir / "repo"
        self.repo_root.mkdir()
        _init_git_repo(self.repo_root)

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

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

    def test_unclosed_frontmatter_when_pyyaml_is_missing(self):
        self._create_minimal_repo()
        template = self.repo_root / ".github" / "ISSUE_TEMPLATE" / "question.md"
        template.write_text("---\nname: Question\n---not-a-delimiter\n")
        validator = Validator(self.repo_root)

        with patch("validate_repository.yaml", None):
            validator.run_all()

        self.assertEqual(
            [(3, "PyYAML not installed; cannot validate YAML files"),
             (4, ".github/ISSUE_TEMPLATE/question.md: unclosed YAML frontmatter")],
            validator.errors,
        )

    def test_issue_frontmatter_requires_a_mapping(self):
        self._create_minimal_repo()
        template = self.repo_root / ".github" / "ISSUE_TEMPLATE" / "question.md"

        for frontmatter in ("null", "- item", "name: [}"):
            with self.subTest(frontmatter=frontmatter):
                template.write_text(f"---\n{frontmatter}\n---\n")
                validator = Validator(self.repo_root)
                validator.validate_contribution_templates()
                self.assertEqual([4], [code for code, _ in validator.errors])

    def test_issue_frontmatter_accepts_utf8_bom(self):
        self._create_minimal_repo()
        template = self.repo_root / ".github" / "ISSUE_TEMPLATE" / "question.md"
        template.write_text("---\nname: Question\n---\n", encoding="utf-8-sig")
        validator = Validator(self.repo_root)

        validator.validate_contribution_templates()

        self.assertEqual([], validator.errors)

    def test_missing_paseo_objects_are_reported_once(self):
        self._create_minimal_repo()
        (self.repo_root / "paseo.json").write_text("{}")
        validator = Validator(self.repo_root)

        validator.run_all()

        self.assertEqual(
            [(5, "paseo.json: missing required key 'worktree'"),
             (5, "paseo.json: missing required key 'scripts'")],
            validator.errors,
        )

    def test_markdown_titles_angles_and_reference_links_pass(self):
        self._create_minimal_repo()
        (self.repo_root / "sp ace.md").touch()
        (self.repo_root / "README.md").write_text(
            '[Title](CONTRIBUTING.md "A title")\n'
            "[Spaces](<sp ace.md>)\n"
            "[Encoded](sp%20ace.md?raw=1#section)\n"
            "[Reference][guide]\n\n"
            "[guide]: CONTRIBUTING.md\n\n"
            "```md\n[Literal example](missing-example.md)\n```\n"
        )
        validator = Validator(self.repo_root)

        validator.validate_local_references()

        self.assertEqual([], validator.errors)

    def test_links_wrapping_images_check_both_destinations(self):
        self._create_minimal_repo()
        (self.repo_root / "README.md").write_text("[![Example](missing.png)](missing.md)\n")
        validator = Validator(self.repo_root)

        validator.validate_local_references()

        self.assertEqual(
            [(7, "README.md: local reference 'missing.md' does not exist"),
             (7, "README.md: local reference 'missing.png' does not exist")],
            validator.errors,
        )

    def test_validation_guide_resolves_links_relative_to_its_directory(self):
        self._create_minimal_repo()
        docs = self.repo_root / "docs"
        docs.mkdir()
        (docs / "validation.md").write_text("[Readme](../README.md) [Missing](missing.md)\n")
        validator = Validator(self.repo_root)

        validator.validate_local_references()

        self.assertEqual(
            [(7, "docs/validation.md: local reference 'missing.md' does not exist")],
            validator.errors,
        )

    def test_reference_checks_cover_research_and_docs_in_path_order(self):
        self._create_minimal_repo()
        for name in ("research/platforms/example.md", "docs/guides/overview.md"):
            page = self.repo_root / name
            page.parent.mkdir(parents=True)
            page.write_text("[Home](../../README.md) [Evidence](../sources.md#pricing)\n")
        (self.repo_root / "docs" / "sources.md").write_text("![Diagram](missing.png)\n")
        (self.repo_root / "GLOSSARY.md").write_text("[Scope](docs/old-scope.md)\n")

        result = self._run_validator("--json")

        self.assertEqual(7, result.returncode, result.stderr)
        self.assertEqual([
            {"code": 7, "message": "GLOSSARY.md: local reference 'docs/old-scope.md' does not exist"},
            {"code": 7, "message": "docs/sources.md: local reference 'missing.png' does not exist"},
            {"code": 7, "message": "research/platforms/example.md: local reference '../sources.md#pricing' does not exist"},
        ], json.loads(result.stdout)["errors"])

    def test_discovery_skips_symlinked_markdown_and_directories(self):
        self._create_minimal_repo()
        outside = self.temp_dir / "outside"
        outside.mkdir()
        page = outside / "notes.md"
        page.write_text("[Missing](missing.md)\n")
        docs = self.repo_root / "docs"
        docs.mkdir()
        try:
            (self.repo_root / "INDEX.md").symlink_to(page)
            (self.repo_root / "research").symlink_to(outside, target_is_directory=True)
            (docs / "link.md").symlink_to(page)
        except OSError as error:
            self.skipTest(str(error))

        result = self._run_validator("--json")

        self.assertEqual(0, result.returncode, result.stdout)

    def _run_validator(self, *args):
        script = Path(__file__).resolve().parent.parent / "scripts" / "validate_repository.py"
        return subprocess.run(
            [sys.executable, str(script), "--repo-root", str(self.repo_root), *args],
            capture_output=True,
            text=True,
        )

    def test_nonstandard_json_constants_only_report_code_two(self):
        self._create_minimal_repo()
        paseo_path = self.repo_root / "paseo.json"
        valid_json = paseo_path.read_text()

        for constant in ("NaN", "Infinity", "-Infinity"):
            with self.subTest(constant=constant):
                # A permissive Paseo check would also reject the teardown type with code 5.
                paseo_path.write_text(valid_json.replace('"echo teardown"', constant))

                result = self._run_validator("--json")

                self.assertEqual(2, result.returncode, result.stderr)
                self.assertEqual("", result.stderr)
                report = json.loads(result.stdout)
                self.assertEqual(2, report["exit_code"])
                self.assertEqual([{
                    "code": 2,
                    "message": f"paseo.json: invalid JSON syntax: non-standard JSON constant {constant}",
                }], report["errors"])

    def test_valid_workflows_with_both_extensions_pass(self):
        self._create_minimal_repo()
        workflows = self.repo_root / ".github" / "workflows"
        (workflows / "second.yaml").write_text((workflows / "test.yml").read_text())

        validator = Validator(self.repo_root)
        validator.run_all()

        self.assertEqual([], validator.errors)

    def test_invalid_yaml_timestamps_keep_all_diagnostics(self):
        self._create_minimal_repo()
        workflow = ".github/workflows/test.yml"
        template = ".github/ISSUE_TEMPLATE/question.md"
        (self.repo_root / workflow).write_text("name: 2026-02-29\n")
        (self.repo_root / template).write_text("---\nname: 2026-12-01T25:00:00Z\n---\n")
        (self.repo_root / ".github" / "PULL_REQUEST_TEMPLATE.md").write_text("")

        for args in ((), ("--json",)):
            with self.subTest(args=args):
                result = self._run_validator(*args)
                self.assertEqual(4, result.returncode, result.stderr)
                self.assertEqual("", result.stderr)
                if args:
                    errors = json.loads(result.stdout)["errors"]
                    self.assertEqual([3, 4, 4], [row["code"] for row in errors])
                for path in (workflow, template, ".github/PULL_REQUEST_TEMPLATE.md"):
                    self.assertIn(path, result.stdout)

    def test_invalid_workflows_report_in_filename_order_across_extensions(self):
        self._create_minimal_repo()
        workflows = self.repo_root / ".github" / "workflows"
        (workflows / "z-bad.yml").write_text("name: [}")
        (workflows / "m-empty.yaml").write_text("")
        (workflows / "a-bad.yaml").write_text("- not a mapping")
        (workflows / "irrelevant.txt").write_text("name: [}")

        result = self._run_validator("--json")

        self.assertEqual(3, result.returncode, result.stderr)
        errors = json.loads(result.stdout)["errors"]
        self.assertEqual([3, 3, 3], [error["code"] for error in errors])
        self.assertEqual([
            ".github/workflows/a-bad.yaml",
            ".github/workflows/m-empty.yaml",
            ".github/workflows/z-bad.yml",
        ], [error["message"].partition(":")[0] for error in errors])
        self.assertIn("YAML root must be a mapping", errors[0]["message"])
        self.assertIn("YAML root must be a mapping", errors[1]["message"])
        self.assertIn("invalid YAML syntax", errors[2]["message"])

    def test_malformed_markdown_paths_report_code_seven_in_both_modes(self):
        self._create_minimal_repo()
        for url in ("missing%00.md", "missing%FF.md", "a" * 4_200 + ".md"):
            (self.repo_root / "README.md").write_text(f"[Malformed]({url})\n")
            for json_output in (False, True):
                with self.subTest(url=url, json_output=json_output):
                    args = ("--json",) if json_output else ()
                    result = self._run_validator(*args)

                    self.assertEqual(7, result.returncode, result.stderr)
                    self.assertEqual("", result.stderr)
                    diagnostic = f"README.md: invalid reference '{url}'"
                    if json_output:
                        report = json.loads(result.stdout)
                        self.assertEqual("fail", report["status"])
                        self.assertEqual(7, report["exit_code"])
                        self.assertEqual([7], [error["code"] for error in report["errors"]])
                        self.assertIn(diagnostic, report["errors"][0]["message"])
                    else:
                        self.assertIn(f"ERROR [7]: {diagnostic}", result.stdout)

    def test_link_path_resolution_errors_are_reported(self):
        self._create_minimal_repo()
        (self.repo_root / "README.md").write_text("[Blocked](blocked.md)\n")
        validator = Validator(self.repo_root)
        original_resolve = Path.resolve

        def resolve(path, *args, **kwargs):
            if path.name == "blocked.md":
                raise PermissionError("path could not be resolved")
            return original_resolve(path, *args, **kwargs)

        with patch.object(Path, "resolve", resolve):
            validator.validate_local_references()

        self.assertEqual([
            (7, "README.md: invalid reference 'blocked.md': path could not be resolved"),
        ], validator.errors)

    def test_json_report_keeps_all_errors_with_the_highest_process_status(self):
        self._create_minimal_repo()
        (self.repo_root / "AGENTS.md").unlink()
        (self.repo_root / "README.md").write_text("[Missing](missing.md)\n")

        result = self._run_validator("--json")

        self.assertEqual(7, result.returncode, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(7, report["exit_code"])
        self.assertEqual([1, 7], [error["code"] for error in report["errors"]])

    def test_symlink_loop_is_a_structured_reference_error(self):
        self._create_minimal_repo()
        loop = self.repo_root / "loop.md"
        try:
            loop.symlink_to(loop.name)
        except (NotImplementedError, OSError) as exc:
            self.skipTest(f"Symlinks are unavailable: {exc}")
        (self.repo_root / "README.md").write_text("[Loop](loop.md)\n")

        result = self._run_validator("--json")

        self.assertEqual(7, result.returncode, result.stderr)
        self.assertEqual("", result.stderr)
        self.assertEqual([7], [error["code"] for error in json.loads(result.stdout)["errors"]])

    def test_root_relative_links_start_at_repo_root(self):
        self._create_minimal_repo()
        docs = self.repo_root / "docs"
        docs.mkdir()
        (docs / "validation.md").write_text("[Contributing](/CONTRIBUTING.md#routing-decisions)\n")
        validator = Validator(self.repo_root)

        validator.validate_local_references()

        self.assertEqual([], validator.errors)
        self.assertEqual([], validator.warnings)

    def test_link_checks_include_agents_and_support(self):
        self._create_minimal_repo()
        for name in ("AGENTS.md", "SUPPORT.md"):
            (self.repo_root / name).write_text("[Missing](missing.md)\n")
        validator = Validator(self.repo_root)

        validator.validate_local_references()

        self.assertEqual([
            (7, "AGENTS.md: local reference 'missing.md' does not exist"),
            (7, "SUPPORT.md: local reference 'missing.md' does not exist"),
        ], validator.errors)

    def test_paseo_config_is_decoded_once(self):
        self._create_minimal_repo()
        validator = Validator(self.repo_root)

        with patch("validate_repository._load_paseo_json", wraps=_load_paseo_json) as load:
            validator.run_all()

        load.assert_called_once()
        self.assertEqual([], validator.errors)

    def test_unreadable_paseo_is_reported_once_with_relative_path(self):
        self._create_minimal_repo()
        (self.repo_root / "paseo.json").write_bytes(b'{ "bad": "\xff" }')

        result = self._run_validator("--json")

        self.assertEqual(2, result.returncode, result.stderr)
        self.assertEqual("", result.stderr)
        self.assertEqual([
            {"code": 2, "message": "paseo.json: invalid UTF-8 at byte 10"},
        ], json.loads(result.stdout)["errors"])

    def test_governance_documents_must_be_nonempty_regular_files(self):
        self._create_minimal_repo()
        license_path = self.repo_root / "LICENSE"
        license_path.unlink()
        license_path.mkdir()
        (self.repo_root / "SUPPORT.md").write_text("")

        result = self._run_validator("--json")

        self.assertEqual(1, result.returncode, result.stderr)
        self.assertEqual([
            {"code": 1, "message": "Governance document must be a regular file: LICENSE"},
            {"code": 1, "message": "Governance document is empty: SUPPORT.md"},
        ], json.loads(result.stdout)["errors"])

    def test_paseo_commands_require_nonempty_strings(self):
        self._create_minimal_repo()
        paseo_file = self.repo_root / "paseo.json"
        valid = paseo_file.read_text()
        for value in (None, 123, [], "", " "):
            with self.subTest(value=value):
                data = json.loads(valid)
                data["scripts"]["diff-check"]["command"] = value
                data["worktree"]["setup"] = [value]
                paseo_file.write_text(json.dumps(data))

                validator = Validator(self.repo_root)
                validator.run_all()

                self.assertEqual([5, 5], [code for code, _ in validator.errors])
                self.assertEqual([], validator.warnings)

    def test_missing_repo_root_has_structured_error(self):
        script = Path(__file__).resolve().parent.parent / "scripts" / "validate_repository.py"
        result = subprocess.run(
            [sys.executable, str(script), "--repo-root", str(self.repo_root / "missing"), "--json"],
            capture_output=True,
            text=True,
        )

        self.assertEqual(1, result.returncode, result.stderr)
        self.assertEqual("", result.stderr)
        self.assertEqual([
            {"code": 1, "message": "Repository root does not exist or is not a directory"},
        ], json.loads(result.stdout)["errors"])

    def test_git_whitespace_includes_stderr(self):
        empty = self.temp_dir / "outside-git"
        empty.mkdir()
        validator = Validator(empty)

        validator.validate_git_whitespace()

        self.assertTrue(validator.errors)
        self.assertTrue(all(code == 6 for code, _ in validator.errors))
        self.assertTrue(any("not a git repository" in message.lower() for _, message in validator.errors))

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
        self.assertEqual(
            {"status": "pass", "exit_code": 0, "errors": [], "warnings": []},
            data,
        )


class TestFixtures(unittest.TestCase):
    def setUp(self):
        self.temp_dir = Path(tempfile.mkdtemp())
        self.repo_root = self.temp_dir / "repo"
        self.repo_root.mkdir()
        _init_git_repo(self.repo_root)

    def tearDown(self):
        shutil.rmtree(self.temp_dir, ignore_errors=True)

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
