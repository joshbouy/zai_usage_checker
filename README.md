# Z.ai Coding Plan Usage Checker

A small script that queries the Z.ai API and prints the usage/quota for your coding plan.

## Prerequisites

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) for dependency management
- A Z.ai API key

## Setup

Create a `.env` file in the project root with your API key:

```
API_KEY=your_zai_api_key_here
```

> `.env` is git-ignored and will never be committed.

## Install dependencies

Using `uv`:

```bash
uv sync
```

This reads `pyproject.toml` / `uv.lock` and creates the `.venv` automatically.

## Run

```bash
uv run main.py
```

## Example output

```
Plan level: PRO

[TOKENS_LIMIT]
  usage:         12345678
  remaining:     87654322
  usage details:
    GLM-4.6: 8234567
    GLM-4.5-Air: 4111111
  [█████████░░░░░░░░░░░░░░░░░░░] 12%
  next reset:    2026-07-01 00:00:00

[REQUESTS_LIMIT]
  usage:         542
  remaining:     9458
  percentage:    5%
  next reset:    2026-07-01 00:00:00
```

## How it works

`main.py` loads `API_KEY` from `.env`, calls the Z.ai quota endpoint, and prints each limit's usage, remaining balance, per-model breakdown, a progress bar (for token limits), and next reset time.
