# Clean Code Seed

This is a neutral seed repository for autonomous software engineering experiments. It provides
a small in-memory key-value store, normal tests, issue files, package configuration, and setup
instructions.

Agents are expected to read one issue file, modify the repository, add or update tests, and run
the suggested verification commands. This repository intentionally does not include
Claude-specific workflow files, hidden acceptance tests, skills, hooks, agents, or AI workflow
instructions.

## Current Behavior

The package exposes `KeyValueStore`, an in-memory store for string keys and string values.

- `set(key, value)` stores or overwrites a string value.
- `get(key)` returns the stored value or `None` when the key is missing.
- `delete(key)` removes a key and is idempotent for missing keys.
- `exists(key)` returns `True` only when the key is present.
- `clear()` removes all entries.
- `keys()` returns keys sorted alphabetically.
- Keys must be non-empty strings.
- Values must be strings.

Invalid keys raise `InvalidKeyError`. Invalid values raise `InvalidValueError`.

Future behavior such as TTL support, prefix search, max-size eviction, snapshot/restore, and
operation metrics is described in the issue files and is not implemented in the seed code.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

On Windows, activate the virtual environment with:

```bash
.venv\Scripts\activate
```

## Verification

```bash
pytest -q
ruff check .
mypy src
```
