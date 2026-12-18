# STATUS.md

## What was built

**prompt-comparison-cli** — a Python CLI that sends the same prompt to multiple local LLMs (Ollama backends) and compares outputs side-by-side in Markdown or JSON. Configurable OpenAI-compatible endpoint. No API keys required — works entirely local.

### Files

| File | Purpose |
|------|---------|
| `idea.md` | Idea specification with VERDICT: BUILD |
| `LICENSE` | MIT License, Copyright (c) 2026 Asdale Dynamics, LLC |
| `README.md` | Documentation with Usage section and copy-paste commands |
| `STATUS.md` | This file |
| `pyproject.toml` | Project metadata and entry point |
| `.gitignore` | Standard Python ignore patterns |
| `prompt_compare/__init__.py` | Package init |
| `prompt_compare/client.py` | HTTP client for Ollama / OpenAI-compatible backends |
| `prompt_compare/comparator.py` | Orchestrates calls to multiple models |
| `prompt_compare/formatter.py` | Markdown and JSON output formatters |
| `prompt_compare/cli.py` | argparse-based command-line interface |
| `tests/test_client.py` | Client tests (offline-safe, mocks urllib) |
| `tests/test_comparator.py` | Comparator tests |
| `tests/test_formatter.py` | Formatter tests |
| `tests/test_cli.py` | CLI argument parsing and orchestration tests |
| `tests/test_integration.py` | End-to-end tests with a real local HTTP server |

## How to run it

```bash
# Install
pip install .

# Compare two local Ollama models (Markdown output)
prompt-compare "Explain quantum computing like I'm five" \
  --model llama3 http://localhost:11434/api/generate llama3:8b \
  --model mixtral http://localhost:11434/api/generate mixtral:7b

# Output as JSON
prompt-compare "Write a Python function" \
  --model codellama http://localhost:11434/api/generate codellama:7b \
  --format json

# Use a config file instead of inline --model flags
prompt-compare "Summarize this article" --config models.json --format markdown

# OpenAI-compatible backend
prompt-compare "Hello" \
  --provider openai \
  --model local-llm http://localhost:8000/v1/chat/completions my-model
```

## Verification results

```
$ python3 -m pytest tests/ -v
============================================ test session starts ============================================
platform linux -- Python 3.13.5, pytest-9.1.1
collected 18 items

tests/test_cli.py::test_main_invokes_comparator_and_prints_markdown PASSED
tests/test_cli.py::test_main_returns_nonzero_on_failures PASSED
tests/test_cli.py::test_main_requires_at_least_one_model PASSED
tests/test_cli.py::test_load_config_from_json PASSED
tests/test_client.py::test_client_call_ollama_returns_output PASSED
tests/test_client.py::test_client_call_openai_returns_output PASSED
tests/test_client.py::test_client_call_handles_network_error PASSED
tests/test_client.py::test_client_call_many_returns_all PASSED
tests/test_client.py::test_model_config_defaults PASSED
tests/test_comparator.py::test_comparator_collects_responses PASSED
tests/test_comparator.py::test_comparator_separates_success_and_failure PASSED
tests/test_comparator.py::test_comparison_result_properties PASSED
tests/test_formatter.py::test_to_markdown_includes_prompt_and_table PASSED
tests/test_formatter.py::test_to_markdown_includes_errors PASSED
tests/test_formatter.py::test_to_json_is_valid_and_complete PASSED
tests/test_formatter.py::test_to_json_handles_errors PASSED
tests/test_integration.py::test_client_integration_ollama_endpoint PASSED
tests/test_integration.py::test_client_integration_openai_endpoint PASSED

============================================== 18 passed in 0.26s ===============================================
```

**All 18 tests pass.** Tests run entirely offline (16 mock-based tests) and also validated with 2 integration tests using a real local HTTP server.

## Known gaps

- No real Ollama backend available in this environment for continuous end-to-end CI testing (integration tests use a fake HTTP server)
- `--model` flags require three separate arguments (NAME ENDPOINT MODEL), not a single space-separated string
- Exit code returns 1 when any model fails, 0 when all succeed
- No `.github/workflows` (intentional, per requirements)
- No API key support (intentional — local-first, no secrets)

## Build & packaging notes

- `pip install .` builds and installs the `prompt-compare` console script
- `pip install -e .` installs in editable mode for development
- Package metadata validated: MIT license, Python >=3.10, keywords as PEP 621 array

## Credits

Built by **Asdale Dynamics, LLC** (Indiana, formed Oct 2026). Copyright (c) 2026 Asdale Dynamics, LLC.