# Repository Validation

This document describes the repository conformance and reproducibility validator for `pick-your-ai-cloud-agents`.

## Overview

The validator (`scripts/validate_repository.py`) performs deterministic, repository-local checks to ensure configuration integrity, governance compliance, and contribution quality. It requires no external infrastructure, provider credentials, or network access.

## Installation

```bash
pip install -r requirements-repository-validation.txt
```

**Required:** Python 3.11+ with PyYAML 6.0.1 (pinned in requirements).

## Usage

```bash
# Run all validations (exit code 0 on success)
python scripts/validate_repository.py

# JSON output for automation
python scripts/validate_repository.py --json

# Specify repository root (default: current directory)
python scripts/validate_repository.py --repo-root /path/to/repo
```

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | All validations passed |
| 1 | Missing required governance document (`AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `README.md`, `SUPPORT.md`) |
| 2 | JSON configuration syntax error (`paseo.json`) |
| 3 | YAML configuration syntax error (`.github/showcase.yml`, workflows, issue template frontmatter) |
| 4 | Contribution template validation error (issue template, PR template) |
| 5 | Paseo configuration validation error (missing/invalid keys) |
| 6 | Git whitespace validation error (`git diff --check`) |
| 7 | Local documentation reference validation error (broken internal links) |

**Multiple failures:** The validator reports all errors but exits with the highest exit code encountered.

## Validations Performed

### 1. Governance Documents (Exit Code 1)
Verifies existence and non-emptiness of:
- `AGENTS.md`
- `CONTRIBUTING.md`
- `LICENSE`
- `README.md`
- `SUPPORT.md`

### 2. JSON Configuration (Exit Code 2)
Validates `paseo.json`:
- Valid JSON syntax
- Required top-level keys: `worktree`, `scripts`
- `worktree.setup`: non-empty array
- `worktree.teardown`: non-empty string
- `scripts.diff-check.command`: object with `command` key

### 3. YAML Configuration (Exit Code 3)
Validates:
- `.github/showcase.yml`: valid YAML with required keys `for`, `icon`, `subtitle`, `chips`
- `.github/workflows/*.yml`: valid YAML syntax
- `.github/ISSUE_TEMPLATE/question.md`: valid YAML frontmatter

### 4. Contribution Templates (Exit Code 4)
Validates:
- `.github/ISSUE_TEMPLATE/question.md`: exists, has YAML frontmatter
- `.github/PULL_REQUEST_TEMPLATE.md`: exists, non-empty

### 5. Paseo Configuration (Exit Code 5)
Additional `paseo.json` checks beyond JSON syntax:
- `worktree.setup` is non-empty array
- `worktree.teardown` is non-empty string
- `scripts.diff-check` exists with `command` key

### 6. Git Whitespace (Exit Code 6)
Runs `git diff --check` on the working tree. Fails on:
- Trailing whitespace
- Non-ASCII characters not in UTF-8
- Other whitespace errors detected by Git

**Coverage:** Validates staged and unstaged changes in the working tree. Does not validate committed history or untracked files not in the index.

### 7. Local Documentation References (Exit Code 7)
Validates Markdown links in `README.md` and `CONTRIBUTING.md`:
- Relative paths resolve to existing files
- External URLs (http/https), anchors (#), and mailto: links are skipped
- Links pointing outside the repository are warned but not failed

## Test Fixtures

Located in `tests/fixtures/`:
- `valid_paseo.json` / `invalid_paseo.json` — Paseo configuration
- `valid_showcase.yml` / `invalid_showcase.yml` — Showcase configuration

## Running Tests

```bash
# Run all tests
python -m unittest discover -s tests -v

# Run specific test class
python -m unittest tests.test_repository_validation.TestValidator -v
python -m unittest tests.test_repository_validation.TestFixtures -v
```

## Limitations

- No network access during validation
- No GitHub Actions workflow semantic validation (requires `actionlint` or GitHub API)
- No credential/secret scanning (intentionally excluded)
- Local reference check only covers `README.md` and `CONTRIBUTING.md` in repository root
- Git whitespace check only covers working tree (staged + unstaged), not committed history
- YAML validation uses safe loader; does not validate against external schemas
- Python 3.11+ required (tested on 3.11, 3.12)

## Contributing

1. Run validator before submitting PR: `python scripts/validate_repository.py`
2. All validations must pass (exit code 0)
3. Add test fixtures for any new validation rules
4. Update this documentation for any behavior changes