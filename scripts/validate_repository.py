#!/usr/bin/env python3
"""
Repository conformance and reproducibility validator.

Validates required governance documents, configuration syntax, contribution templates,
Paseo configuration, Git whitespace, and local documentation references.

Exit codes:
    0: All validations passed
    1: Missing required governance document
    2: JSON configuration syntax error
    3: YAML configuration syntax error
    4: Contribution template validation error
    5: Paseo configuration validation error
    6: Git whitespace validation error
    7: Local documentation reference validation error
"""

import json
import subprocess
import sys
from pathlib import Path
from typing import List, Tuple, Optional
from urllib.parse import unquote, urlsplit

try:
    import yaml
except ImportError:
    yaml = None

try:
    from mistune import create_markdown
except ImportError:
    create_markdown = None


class ValidationError(Exception):
    def __init__(self, message: str, exit_code: int):
        super().__init__(message)
        self.exit_code = exit_code


class Validator:
    def __init__(self, repo_root: Path, json_output: bool = False):
        self.repo_root = repo_root
        self.json_output = json_output
        self.errors: List[Tuple[int, str]] = []
        self.warnings: List[str] = []

    def _add_error(self, exit_code: int, message: str):
        self.errors.append((exit_code, message))

    def _add_warning(self, message: str):
        self.warnings.append(message)

    def _read_file(self, path: Path) -> Optional[str]:
        try:
            return path.read_text(encoding="utf-8")
        except FileNotFoundError:
            return None
        except Exception as e:
            self._add_error(1, f"Failed to read {path}: {e}")
            return None

    def validate_governance_documents(self):
        required_docs = [
            "AGENTS.md",
            "CONTRIBUTING.md",
            "LICENSE",
            "README.md",
            "SUPPORT.md",
        ]
        for doc in required_docs:
            path = self.repo_root / doc
            if not path.exists():
                self._add_error(1, f"Missing required governance document: {doc}")
            elif path.stat().st_size == 0:
                self._add_warning(f"Governance document is empty: {doc}")

    def validate_json_config(self):
        paseo_path = self.repo_root / "paseo.json"
        content = self._read_file(paseo_path)
        if content is None:
            self._add_error(2, "paseo.json not found")
            return

        def reject_constant(value):
            raise ValueError(f"non-standard JSON constant {value}")

        try:
            data = json.loads(content, parse_constant=reject_constant)
        except ValueError as e:
            self._add_error(2, f"paseo.json: invalid JSON syntax: {e}")
            return

        if not isinstance(data, dict):
            self._add_error(2, f"paseo.json: JSON root must be an object, got {type(data).__name__}")
            return

        if "worktree" not in data:
            self._add_error(5, "paseo.json: missing required key 'worktree'")
        if "scripts" not in data:
            self._add_error(5, "paseo.json: missing required key 'scripts'")
            return

        scripts = data["scripts"]
        if not isinstance(scripts, dict):
            self._add_error(5, "paseo.json: 'scripts' must be an object")
        elif "diff-check" not in scripts:
            self._add_error(5, "paseo.json: missing required script 'diff-check'")
        else:
            diff_check = scripts["diff-check"]
            if not isinstance(diff_check, dict) or "command" not in diff_check:
                self._add_error(5, "paseo.json: 'diff-check' must be an object with 'command'")
            elif diff_check["command"] != "git diff --check":
                self._add_warning(f"paseo.json: 'diff-check.command' is '{diff_check['command']}', expected 'git diff --check'")

    def validate_yaml_configs(self):
        if yaml is None:
            self._add_error(3, "PyYAML not installed; cannot validate YAML files")
            return

        showcase_path = self.repo_root / ".github" / "showcase.yml"
        content = self._read_file(showcase_path)
        if content is None:
            self._add_error(3, ".github/showcase.yml not found")
        else:
            try:
                data = yaml.safe_load(content)
                if not isinstance(data, dict):
                    self._add_error(3, f".github/showcase.yml: YAML root must be a mapping, got {type(data).__name__}")
                else:
                    required_keys = ["for", "icon", "subtitle", "chips"]
                    for key in required_keys:
                        if key not in data:
                            self._add_error(3, f".github/showcase.yml: missing required key '{key}'")
            except yaml.YAMLError as e:
                self._add_error(3, f".github/showcase.yml: invalid YAML syntax: {e}")

        workflows_dir = self.repo_root / ".github" / "workflows"
        if workflows_dir.exists():
            for workflow_file in sorted([*workflows_dir.glob("*.yml"), *workflows_dir.glob("*.yaml")]):
                content = self._read_file(workflow_file)
                if content:
                    try:
                        data = yaml.safe_load(content)
                        if not isinstance(data, dict):
                            self._add_error(3, f"{workflow_file.relative_to(self.repo_root)}: YAML root must be a mapping, got {type(data).__name__}")
                    except yaml.YAMLError as e:
                        self._add_error(3, f"{workflow_file.relative_to(self.repo_root)}: invalid YAML syntax: {e}")

    def validate_contribution_templates(self):
        issue_template = self.repo_root / ".github" / "ISSUE_TEMPLATE" / "question.md"
        content = self._read_file(issue_template)
        if content is None:
            self._add_error(4, ".github/ISSUE_TEMPLATE/question.md not found")
        else:
            lines = content.lstrip("\ufeff").splitlines()
            if not lines or lines[0] != "---":
                self._add_error(4, ".github/ISSUE_TEMPLATE/question.md: missing YAML frontmatter")
            else:
                try:
                    closing_line = lines.index("---", 1)
                except ValueError:
                    self._add_error(4, ".github/ISSUE_TEMPLATE/question.md: unclosed YAML frontmatter")
                else:
                    if yaml is not None:
                        try:
                            frontmatter = yaml.safe_load("\n".join(lines[1:closing_line]))
                        except yaml.YAMLError as e:
                            self._add_error(4, f".github/ISSUE_TEMPLATE/question.md: invalid frontmatter: {e}")
                        else:
                            if not isinstance(frontmatter, dict):
                                self._add_error(4, ".github/ISSUE_TEMPLATE/question.md: frontmatter must be a mapping")

        pr_template = self.repo_root / ".github" / "PULL_REQUEST_TEMPLATE.md"
        content = self._read_file(pr_template)
        if content is None:
            self._add_error(4, ".github/PULL_REQUEST_TEMPLATE.md not found")
        elif len(content.strip()) == 0:
            self._add_error(4, ".github/PULL_REQUEST_TEMPLATE.md: empty file")

    def validate_paseo_configuration(self):
        paseo_path = self.repo_root / "paseo.json"
        content = self._read_file(paseo_path)
        if content is None:
            return

        try:
            data = json.loads(content)
        except json.JSONDecodeError:
            return

        if not isinstance(data, dict) or "worktree" not in data:
            return

        worktree = data["worktree"]
        if not isinstance(worktree, dict):
            self._add_error(5, "paseo.json: 'worktree' must be an object")
            return

        if "setup" not in worktree:
            self._add_error(5, "paseo.json: worktree missing 'setup' array")
        elif not isinstance(worktree["setup"], list) or len(worktree["setup"]) == 0:
            self._add_error(5, "paseo.json: worktree.setup must be a non-empty array")

        if "teardown" not in worktree:
            self._add_error(5, "paseo.json: worktree missing 'teardown'")
        elif not isinstance(worktree["teardown"], str) or len(worktree["teardown"].strip()) == 0:
            self._add_error(5, "paseo.json: worktree.teardown must be a non-empty string")

    def validate_git_whitespace(self):
        try:
            # Check unstaged changes
            result = subprocess.run(
                ["git", "diff", "--check"],
                cwd=self.repo_root,
                capture_output=True,
                text=True,
                timeout=30,
            )
            if result.returncode != 0:
                output = result.stdout.strip()
                if output:
                    self._add_error(6, f"Git whitespace validation failed (unstaged):\n{output}")
                else:
                    self._add_error(6, "Git whitespace validation failed (unstaged, no output)")

            # Check staged changes
            result = subprocess.run(
                ["git", "diff", "--cached", "--check"],
                cwd=self.repo_root,
                capture_output=True,
                text=True,
                timeout=30,
            )
            if result.returncode != 0:
                output = result.stdout.strip()
                if output:
                    self._add_error(6, f"Git whitespace validation failed (staged):\n{output}")
                else:
                    self._add_error(6, "Git whitespace validation failed (staged, no output)")
        except subprocess.TimeoutExpired:
            self._add_error(6, "Git whitespace validation timed out")
        except FileNotFoundError:
            self._add_error(6, "Git command not found")
        except Exception as e:
            self._add_error(6, f"Git whitespace validation error: {e}")

    def validate_local_references(self):
        if create_markdown is None:
            self._add_error(7, "Mistune not installed; cannot validate Markdown references")
            return

        markdown = create_markdown(renderer="ast", plugins=["table"])
        repo_root = self.repo_root.resolve()
        for relative_file in ("README.md", "CONTRIBUTING.md", "docs/validation.md"):
            md_file = repo_root / relative_file
            content = self._read_file(md_file)
            if content is None:
                continue

            pending = list(reversed(markdown(content)))
            while pending:
                token = pending.pop()
                pending.extend(reversed(token.get("children", [])))
                if token["type"] not in ("link", "image"):
                    continue

                url = token["attrs"]["url"]
                try:
                    destination = urlsplit(url)
                except ValueError:
                    self._add_error(7, f"{relative_file}: invalid reference '{url}'")
                    continue
                if destination.scheme or destination.netloc or not destination.path:
                    continue

                try:
                    target_path = (md_file.parent / unquote(destination.path)).resolve()
                except (OSError, RuntimeError, ValueError):
                    self._add_error(7, f"{relative_file}: invalid reference '{url}'")
                    continue
                try:
                    target_path.relative_to(repo_root)
                except ValueError:
                    self._add_warning(f"{relative_file}: reference '{url}' points outside repository")
                    continue

                if not target_path.exists():
                    self._add_error(7, f"{relative_file}: local reference '{url}' does not exist")

    def run_all(self):
        self.validate_governance_documents()
        self.validate_json_config()
        self.validate_yaml_configs()
        self.validate_contribution_templates()
        self.validate_paseo_configuration()
        self.validate_git_whitespace()
        self.validate_local_references()

    def report(self) -> int:
        if not self.errors:
            if self.json_output:
                print(json.dumps({"status": "pass", "warnings": self.warnings}))
            else:
                print("All validations passed.")
                for w in self.warnings:
                    print(f"  WARNING: {w}")
            return 0

        max_exit_code = max(ec for ec, _ in self.errors)
        if self.json_output:
            print(json.dumps({
                "status": "fail",
                "exit_code": max_exit_code,
                "errors": [{"code": ec, "message": msg} for ec, msg in self.errors],
                "warnings": self.warnings
            }))
        else:
            for ec, msg in self.errors:
                print(f"  ERROR [{ec}]: {msg}")
            for w in self.warnings:
                print(f"  WARNING: {w}")

        return max_exit_code


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Repository conformance validator")
    parser.add_argument("--json", action="store_true", help="Output results as JSON")
    parser.add_argument("--repo-root", type=Path, default=Path.cwd(), help="Repository root path")
    args = parser.parse_args()

    validator = Validator(args.repo_root.resolve(), json_output=args.json)
    validator.run_all()
    return validator.report()


if __name__ == "__main__":
    sys.exit(main())