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
import stat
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


def _load_paseo_json(content: str) -> object:
    def reject_constant(value: str):
        raise ValueError(f"non-standard JSON constant {value}")

    return json.loads(content, parse_constant=reject_constant)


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

    def _read_file(self, relative_path: str, exit_code: int, *, required: bool = True) -> Optional[str]:
        try:
            return (self.repo_root / relative_path).read_text(encoding="utf-8")
        except FileNotFoundError:
            if required:
                self._add_error(exit_code, f"{relative_path}: file not found")
        except UnicodeDecodeError as e:
            self._add_error(exit_code, f"{relative_path}: invalid UTF-8 at byte {e.start}")
        except OSError as e:
            self._add_error(exit_code, f"{relative_path}: could not read file: {e.strerror or type(e).__name__}")
        return None

    def validate_governance_documents(self):
        for doc in ("AGENTS.md", "CONTRIBUTING.md", "LICENSE", "README.md", "SUPPORT.md"):
            try:
                info = (self.repo_root / doc).stat()
            except FileNotFoundError:
                self._add_error(1, f"Missing required governance document: {doc}")
                continue
            except OSError as e:
                self._add_error(1, f"{doc}: could not inspect document: {e.strerror or type(e).__name__}")
                continue

            if not stat.S_ISREG(info.st_mode):
                self._add_error(1, f"Governance document must be a regular file: {doc}")
            elif info.st_size == 0:
                self._add_error(1, f"Governance document is empty: {doc}")

    def validate_json_config(self) -> Optional[dict]:
        content = self._read_file("paseo.json", 2)
        if content is None:
            return None

        try:
            data = _load_paseo_json(content)
        except ValueError as e:
            self._add_error(2, f"paseo.json: invalid JSON syntax: {e}")
            return None

        if not isinstance(data, dict):
            self._add_error(2, f"paseo.json: JSON root must be an object, got {type(data).__name__}")
            return None

        return data

    def _read_yaml_mapping(self, relative_path: str) -> Optional[dict]:
        content = self._read_file(relative_path, 3)
        if content is None:
            return None

        try:
            # Invalid calendar dates in unquoted YAML scalars raise ValueError.
            data = yaml.safe_load(content)
        except (yaml.YAMLError, ValueError) as e:
            self._add_error(3, f"{relative_path}: invalid YAML syntax: {e}")
            return None

        if not isinstance(data, dict):
            self._add_error(3, f"{relative_path}: YAML root must be a mapping, got {type(data).__name__}")
            return None

        return data

    def validate_yaml_configs(self):
        if yaml is None:
            self._add_error(3, "PyYAML not installed; cannot validate YAML files")
            return

        showcase = self._read_yaml_mapping(".github/showcase.yml")
        if showcase is not None:
            for key in ("for", "icon", "subtitle", "chips"):
                if key not in showcase:
                    self._add_error(3, f".github/showcase.yml: missing required key '{key}'")

        workflows_dir = self.repo_root / ".github" / "workflows"
        if not workflows_dir.is_dir():
            return

        for workflow in sorted(workflows_dir.iterdir(), key=lambda path: path.name):
            if workflow.suffix in (".yml", ".yaml") and workflow.is_file():
                self._read_yaml_mapping(workflow.relative_to(self.repo_root).as_posix())

    def validate_contribution_templates(self):
        content = self._read_file(".github/ISSUE_TEMPLATE/question.md", 4)
        if content is not None:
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
                        except (yaml.YAMLError, ValueError) as e:
                            self._add_error(4, f".github/ISSUE_TEMPLATE/question.md: invalid frontmatter: {e}")
                        else:
                            if not isinstance(frontmatter, dict):
                                self._add_error(4, ".github/ISSUE_TEMPLATE/question.md: frontmatter must be a mapping")

        content = self._read_file(".github/PULL_REQUEST_TEMPLATE.md", 4)
        if content is not None and not content.strip():
            self._add_error(4, ".github/PULL_REQUEST_TEMPLATE.md: empty file")

    def validate_paseo_configuration(self, data: dict):
        has_worktree = "worktree" in data
        if not has_worktree:
            self._add_error(5, "paseo.json: missing required key 'worktree'")
        if "scripts" not in data:
            self._add_error(5, "paseo.json: missing required key 'scripts'")
        else:
            scripts = data["scripts"]
            if not isinstance(scripts, dict):
                self._add_error(5, "paseo.json: 'scripts' must be an object")
            elif "diff-check" not in scripts:
                self._add_error(5, "paseo.json: missing required script 'diff-check'")
            else:
                diff_check = scripts["diff-check"]
                command = diff_check.get("command") if isinstance(diff_check, dict) else None
                if not isinstance(command, str) or not command.strip():
                    self._add_error(5, "paseo.json: diff-check.command must be a non-empty string")
                elif command != "git diff --check":
                    self._add_warning(f"paseo.json: 'diff-check.command' is '{command}', expected 'git diff --check'")

        if not has_worktree:
            return
        worktree = data["worktree"]
        if not isinstance(worktree, dict):
            self._add_error(5, "paseo.json: 'worktree' must be an object")
            return

        setup = worktree.get("setup")
        if not isinstance(setup, list) or not setup or any(
            not isinstance(step, str) or not step.strip() for step in setup
        ):
            self._add_error(5, "paseo.json: worktree.setup must be a non-empty array of non-empty strings")

        teardown = worktree.get("teardown")
        if not isinstance(teardown, str) or not teardown.strip():
            self._add_error(5, "paseo.json: worktree.teardown must be a non-empty string")

    def validate_git_whitespace(self):
        try:
            for scope, args in (("unstaged", ["--check"]), ("staged", ["--cached", "--check"])):
                result = subprocess.run(
                    ["git", "diff", *args],
                    cwd=self.repo_root,
                    capture_output=True,
                    encoding="utf-8",
                    errors="replace",
                    timeout=30,
                )
                if result.returncode != 0:
                    output = "\n".join(part.strip() for part in (result.stdout, result.stderr) if part.strip())
                    diagnostic = output or f"Git exited with {result.returncode} without output"
                    self._add_error(6, f"Git whitespace validation failed ({scope}):\n{diagnostic}")
        except subprocess.TimeoutExpired:
            self._add_error(6, "Git whitespace validation timed out")
        except FileNotFoundError:
            self._add_error(6, "Git command not found")
        except OSError as e:
            self._add_error(6, f"Git whitespace validation error: {e.strerror or type(e).__name__}")

    def validate_local_references(self):
        if create_markdown is None:
            self._add_error(7, "Mistune not installed; cannot validate Markdown references")
            return

        markdown = create_markdown(renderer="ast", plugins=["table"])
        repo_root = self.repo_root.resolve()
        documents = ["README.md", "CONTRIBUTING.md", "AGENTS.md", "SUPPORT.md",
                     "GLOSSARY.md", "INDEX.md", "ROADMAP.md"]
        for directory in ("docs", "research"):
            root = repo_root / directory
            if root.is_symlink():
                continue
            documents.extend(sorted(
                path.relative_to(repo_root).as_posix()
                for path in root.rglob("*.md")
                if not path.is_symlink() and path.is_file()
            ))

        for relative_file in documents:
            md_file = repo_root / relative_file
            try:
                if md_file.is_symlink() or repo_root not in md_file.resolve().parents:
                    continue
            except (OSError, RuntimeError) as e:
                reason = getattr(e, "strerror", None) or str(e)
                self._add_error(7, f"{relative_file}: could not resolve document: {reason}")
                continue
            content = self._read_file(relative_file, 7, required=False)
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
                    if destination.scheme or destination.netloc or not destination.path:
                        continue

                    local_path = unquote(destination.path, errors="strict")
                    if "\x00" in local_path:
                        raise ValueError("decoded path contains a NUL character")

                    parent = repo_root if local_path.startswith("/") else md_file.parent
                    target_path = (parent / local_path.lstrip("/")).resolve()
                    try:
                        target_path.relative_to(repo_root)
                    except ValueError:
                        self._add_warning(f"{relative_file}: reference '{url}' points outside repository")
                        continue

                    target_path.stat()
                except FileNotFoundError:
                    self._add_error(7, f"{relative_file}: local reference '{url}' does not exist")
                except (OSError, RuntimeError, ValueError) as e:
                    reason = getattr(e, "strerror", None) or str(e)
                    self._add_error(7, f"{relative_file}: invalid reference '{url}': {reason}")

    def run_all(self):
        if not self.repo_root.is_dir():
            self._add_error(1, "Repository root does not exist or is not a directory")
            return

        self.validate_governance_documents()
        paseo = self.validate_json_config()
        self.validate_yaml_configs()
        self.validate_contribution_templates()
        if paseo is not None:
            self.validate_paseo_configuration(paseo)
        self.validate_git_whitespace()
        self.validate_local_references()

    def report(self) -> int:
        exit_code = max((code for code, _ in self.errors), default=0)
        if self.json_output:
            print(json.dumps({
                "status": "fail" if exit_code else "pass",
                "exit_code": exit_code,
                "errors": [{"code": code, "message": msg} for code, msg in self.errors],
                "warnings": self.warnings,
            }))
        else:
            if not self.errors:
                print("All validations passed.")
            for code, msg in self.errors:
                print(f"  ERROR [{code}]: {msg}")
            for warning in self.warnings:
                print(f"  WARNING: {warning}")

        return exit_code


def main():
    import argparse
    parser = argparse.ArgumentParser(description="Repository conformance validator")
    parser.add_argument("--json", action="store_true", help="Output results as JSON")
    parser.add_argument("--repo-root", type=Path, default=Path.cwd(), help="Repository root path")
    args = parser.parse_args()

    validator = Validator(args.repo_root, json_output=args.json)
    validator.run_all()
    return validator.report()


if __name__ == "__main__":
    sys.exit(main())
