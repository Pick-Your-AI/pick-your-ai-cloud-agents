# Repository Validation

This document describes the repository conformance and reproducibility validator for `pick-your-ai-cloud-agents`.

## Overview

The validator (`scripts/validate_repository.py`) performs deterministic, repository-local checks to ensure configuration integrity, governance compliance, and contribution quality. Run it locally after installing the pinned dependencies. Validation requires no external infrastructure, provider credentials, or network access. Both success and failure JSON reports contain `status`, `exit_code`, `errors`, and `warnings`.

## Installation

```bash
python -m pip install -r requirements-repository-validation.txt
```

**Required:** Python 3.11 or newer for the full validation and test suite (Python 3.8+ suffices for `requirements-repository-validation.txt` alone, which pins PyYAML for YAML parsing and Mistune for Markdown parsing).

Handoff validation has separate offline dependencies (Python 3.11 or newer):

```bash
python -m pip install -r requirements-validation.txt
python scripts/validate_handoff.py
python -m unittest tests/test_handoff.py -v
```

Set `PYA_RESEARCH_CHECKOUT` to a local pinned research checkout to enable the
source and catalog cross-check tests.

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
| 1 | Invalid repository root or missing, empty, or non-file governance document |
| 2 | Invalid JSON syntax or a non-object root in `paseo.json` |
| 3 | YAML configuration error (`.github/showcase.yml` and workflows), or missing PyYAML |
| 4 | Contribution template validation error (issue template, PR template) |
| 5 | Paseo configuration validation error (missing/invalid keys) |
| 6 | Git whitespace validation error (`git diff --check`) |
| 7 | Local Markdown reference error, or missing Mistune |

**Multiple failures:** The validator reports all errors but exits with the highest exit code encountered.

## Validations Performed

### 1. Governance Documents (Exit Code 1)
Requires these governance documents to be nonempty regular files:
- `AGENTS.md`
- `CONTRIBUTING.md`
- `LICENSE`
- `README.md`
- `SUPPORT.md`

### 2. JSON Configuration (Exit Code 2)
Requires `paseo.json` to be valid JSON with an object at the root. Non-standard numeric constants such as `NaN`, `Infinity`, and `-Infinity` return exit code 2. See Exit Code 5 for key and value checks after parsing.

### 3. YAML Configuration (Exit Code 3)
Validates:
- `.github/showcase.yml`: a YAML mapping with `for`, `icon`, `subtitle`, and `chips`. This local smoke check checks key presence. The shared showcase tooling owns schema validation.
- Existing `.yml` and `.yaml` files in `.github/workflows/` must parse as YAML mappings. The validator reports workflow errors in filename order.

### 4. Contribution Templates (Exit Code 4)
Validates:
- `.github/ISSUE_TEMPLATE/question.md`: exists and has closed YAML frontmatter that parses as a mapping
- `.github/PULL_REQUEST_TEMPLATE.md`: exists, non-empty

### 5. Paseo Configuration (Exit Code 5)
Checks keys and values in `paseo.json` after JSON parsing:
- Top-level `worktree` and `scripts` exist and are objects
- `worktree.setup` is a nonempty array of nonempty strings
- `worktree.teardown` is non-empty string
- `scripts.diff-check.command` is a nonempty string

### 6. Git Whitespace (Exit Code 6)
Runs `git diff --check` and `git diff --cached --check` for unstaged and staged changes. Use `git diff --check main...HEAD` locally to check committed branch changes against the local `main`. Untracked files are outside these checks.

### 7. Local Documentation References (Exit Code 7)
Parses Markdown links and images in `README.md`, `CONTRIBUTING.md`, `AGENTS.md`, `SUPPORT.md`, `GLOSSARY.md`, `INDEX.md`, `ROADMAP.md`, and all Markdown files (`*.md`) under `docs/` and `research/`. The check skips symbolic links and source documents that resolve outside the repository. Paths beginning with `/` resolve from the repository root. Other paths resolve from the source document. Link titles, angle-bracket paths, percent-encoded filenames, reference links, and linked images are handled by the Markdown parser. Code examples are ignored.

The check skips external URLs and anchor-only links. It strips fragments and query strings when checking local file existence. Malformed local paths, including encoded NUL characters or invalid UTF-8, produce exit code 7. Outside-repository references produce warnings. HTML links and anchor targets within a file are outside this check.

## Test Fixtures

Located in `tests/fixtures/`:
- `valid_paseo.json` / `invalid_paseo.json` — Paseo configuration
- `valid_showcase.yml` / `invalid_showcase.yml` — Showcase configuration

## Running Tests

```bash
# Run the validator and repository test suites (including llms.txt and INDEX.md checks)
python -m unittest discover -s tests -p 'test_*.py' -v

# Run specific test class
PYTHONPATH=tests python -m unittest test_repository_validation.TestValidator -v
PYTHONPATH=tests python -m unittest test_repository_validation.TestFixtures -v
```

Note:
- `tests/test_llms_inoculation.py` verifies `llms.txt` structure/links and a test-local heuristic detector; it does not test runtime agent behavior.
- `tests/test_vocab_index.py` verifies that `INDEX.md` local links resolve and all tracked files (excluding `NOT_INDEXED`) are covered.

## Limitations

- No network access during validation
- No GitHub Actions workflow semantic validation (requires `actionlint` or GitHub API)
- No credential/secret scanning (intentionally excluded)
- YAML validation uses safe loader; does not validate against external schemas

## Contributing

1. Run validator before submitting PR: `python scripts/validate_repository.py`
2. All validations must pass (exit code 0)
3. Add test fixtures for any new validation rules
4. Update this documentation for any behavior changes
