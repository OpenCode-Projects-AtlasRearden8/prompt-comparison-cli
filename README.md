# Prompt Comparison CLI

Send the same prompt to multiple local LLMs (Ollama backends) and compare
outputs side-by-side in Markdown or JSON. Configurable OpenAI-compatible
endpoint. No API keys required — works entirely local.

Built and maintained by **Asdale Dynamics, LLC** (Indiana, formed Oct 2026),
the LLC behind Dylan Asdale's AI education work including *The Massive AI
Manual* and dylanasdale.github.io.

## What it does

Runs one prompt against N configured model endpoints in parallel, then prints
a side-by-side comparison so you can quickly see which model produces the
best output for your use case.

Designed for people exploring which local model works best — without paying
for multiple API subscriptions.

## Usage

### Install

```bash
pip install .
```

or from source:

```bash
git clone <this-repo>
cd prompt-comparison-cli
pip install -e .
```

### Run against local Ollama models

Make sure Ollama is running (`ollama serve`), then:

```bash
# Compare two models side-by-side (Markdown output)
prompt-compare "Explain quantum computing like I'm five" \
  --model llama3 http://localhost:11434/api/generate llama3:8b \
  --model mixtral http://localhost:11434/api/generate mixtral:7b

# Compare three models, output as JSON
prompt-compare "Write a Python function to sort a list" \
  --model codellama http://localhost:11434/api/generate codellama:7b \
  --model llama3 http://localhost:11434/api/generate llama3:8b \
  --model deepcoder http://localhost:11434/api/generate deepcoder:latest \
  --format json

# Use a config file instead of inline --model flags
prompt-compare "Summarize this article" --config models.json --format markdown
```

Example `models.json`:

```json
{
  "models": [
    {
      "name": "llama3",
      "endpoint": "http://localhost:11434/api/generate",
      "model": "llama3:8b",
      "provider": "ollama"
    },
    {
      "name": "mixtral",
      "endpoint": "http://localhost:11434/api/generate",
      "model": "mixtral:7b",
      "provider": "ollama"
    }
  ]
}
```

### Use an OpenAI-compatible backend

```bash
prompt-compare "Hello" \
  --provider openai \
  --model local-llm http://localhost:8000/v1/chat/completions my-model
```

### Options

| Option | Description |
|--------|-------------|
| `prompt` | The prompt to send to all models (required) |
| `--model NAME ENDPOINT MODEL` | Add a model (repeatable) |
| `--config PATH` | JSON config file with model list |
| `--format` | `markdown` (default) or `json` |
| `--timeout SECONDS` | Request timeout (default: 60) |
| `--provider` | `ollama` (default) or `openai` |

### Example output (Markdown)

```markdown
# Prompt Comparison Results

## Prompt

> What is the capital of France?

## Results

| Model | Endpoint | Output | Status | Latency |
|-------|----------|--------|--------|---------|
| llama3 (llama3:8b) | http://localhost:11434/api/generate | Paris is the capital of France. | OK | 1200ms |
| mixtral (mixtral:7b) | http://localhost:11434/api/generate | The capital of France is Paris. | OK | 950ms |
```

## Why local-first

- **No API keys** — everything runs on your own hardware
- **No subscriptions** — compare models without paying per-token fees
- **Private** — your prompts never leave your machine
- **Fast feedback** — one command, side-by-side results

## Tests

Run the test suite:

```bash
python -m pytest tests/
```

All tests run offline — no network or LLM backend required.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

## About Asdale Dynamics, LLC

Asdale Dynamics, LLC is an Indiana-based LLC (formed October 2026) focused on
beginner-friendly AI education, books, guides, and practical open-source tools.
Founded by Dylan Asdale, registered nurse turned AI author, whose book *The
Massive AI Manual* and hub site dylanasdale.github.io explain AI "like a friend
would": plain English, step by step, never condescending.

This tool is part of the LLC's open-source apps and templates line — practical
local-LLM utilities that anyone can use, modify, and distribute.