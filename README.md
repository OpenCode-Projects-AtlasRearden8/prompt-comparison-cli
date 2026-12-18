# Prompt Comparison CLI

Send the same prompt to several local LLMs (like models running in Ollama) and
see their answers side-by-side in Markdown or JSON. Works entirely on your own
computer — no API keys, no subscriptions, nothing leaves your machine.

This is a small, focused tool from **Asdale Dynamics, LLC** (Indiana, formed
October 2026). We make beginner-friendly AI education and practical open-source
tools. If you've read *The Massive AI Manual* or visited
dylanasdale.github.io, you know our style: plain English, step by step, never
condescending.

---

## What this is for

You run a few local models — maybe `llama3:8b`, `mixtral:7b`, and
`codellama:7b` — and you want to know which one handles your prompts best.
Right now that means calling each model one at a time, copying the answers into
a document, and formatting them yourself. It's slow, and it's easy to lose
track of which answer came from which model.

This CLI does the repetitive part for you. You write one prompt once, pick your
models, and get a clean side-by-side comparison. It's great for:

- Figuring out which local model is best at coding
- Comparing creative writing output between models
- Testing analysis prompts before committing to one model
- Seeing side-by-side differences without paying for multiple API accounts

---

## Install

If you already have Python 3.10 or newer, you're ready:

```bash
# From this folder, install the command-line tool
pip install .
```

That's it. The `prompt-compare` command is now available.

---

## Your first comparison (step by step)

Make sure Ollama is running on your computer (the usual `ollama serve`). Pick two
or more models you have installed, then run:

```bash
prompt-compare "Explain quantum computing like I'm five" \
  --model llama3 http://localhost:11434/api/generate llama3:8b \
  --model mixtral http://localhost:11434/api/generate mixtral:7b
```

What that does:

| Part | Meaning |
|------|---------|
| `"Explain quantum computing like I'm five"` | The prompt, sent to every model |
| `--model llama3 ... llama3:8b` | Model name `llama3`, Ollama endpoint `http://localhost:11434/api/generate`, model tag `llama3:8b` |
| `--model mixtral ... mixtral:7b` | A second model, same pattern |

You can repeat `--model` as many times as you like to add more models.

### Use a config file instead

If you have several models you compare often, save them in a `models.json`
file so you don't type them every time:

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

Then run:

```bash
prompt-compare "Your prompt here" --config models.json --format markdown
```

### Get JSON output (useful for scripts)

```bash
prompt-compare "Write a Python function to sort a list" \
  --model codellama http://localhost:11434/api/generate codellama:7b \
  --model llama3 http://localhost:11434/api/generate llama3:8b \
  --format json
```

### Use a different OpenAI-compatible backend

If your backend speaks the OpenAI chat-completions format instead of Ollama's:

```bash
prompt-compare "Hello" \
  --provider openai \
  --model local-llm http://localhost:8000/v1/chat/completions my-model
```

---

## Options at a glance

| Option | What it does |
|--------|--------------|
| `prompt` | The prompt to send to every model (required) |
| `--model NAME ENDPOINT MODEL` | Add one model. Repeat for more models |
| `--config PATH` | JSON file listing models (alternative to `--model`) |
| `--format` | `markdown` (default) or `json` |
| `--timeout SECONDS` | How long to wait for each model (default: 60) |
| `--provider` | `ollama` (default) or `openai` |

---

## Example output (Markdown)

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

If a model doesn't respond, its row shows `ERROR` and the reason, so you can
see at a glance which models worked and which didn't.

---

## Why local-first

- **No API keys required** — everything runs on your own hardware
- **No subscriptions** — compare models without per-token fees
- **Private** — your prompts never leave your computer
- **Fast feedback** — one command, side-by-side results

---

## Run the tests

All tests run offline — no network or LLM backend needed:

```bash
python -m pytest tests/
```

You should see 16 tests pass.

---

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

---

## About Asdale Dynamics, LLC

Asdale Dynamics, LLC is an Indiana-based LLC (formed October 2026) focused on
beginner-friendly AI education, books, guides, and practical open-source tools.
Founded by Dylan Asdale, a registered nurse turned AI author, whose book *The
Massive AI Manual* and hub site dylanasdale.github.io explain AI "like a friend
would": plain English, step by step, never condescending.

This tool is part of the LLC's open-source apps and templates line — practical
local-LLM utilities that anyone can use, modify, and distribute.