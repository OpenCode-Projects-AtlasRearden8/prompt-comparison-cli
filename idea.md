Problem: A developer with three Ollama models (llama3:8b, mixtral:7b, codellama:7b) needs to send the same coding prompt to all three and quickly determine which produces the most accurate, readable output, but currently has to manually query each model's HTTP endpoint, capture the raw text, and manually format comparisons in a text editor — a 10+ minute process per prompt that becomes impractical for iterative evaluation.

Who: AI enthusiasts, developers, and researchers who run local Ollama installations and need to systematically evaluate which local model works best for their specific use case (coding, creative writing, analysis, etc.) without paying for multiple API subscriptions.

Today: They manually query each model through separate terminal commands or the Ollama web UI at http://localhost:11434, copy results into a spreadsheet, and spend significant time formatting side-by-side comparisons. This is time-consuming, error-prone, and discourages repeated testing. Some pay for multiple OpenAI API keys just to compare models, wasting $50+/month.

Alternatives:
1. Ollama web UI — only shows one model at a time, no side-by-side comparison, requires manual copy/paste and formatting, no export format
2. Custom one-off Python scripts per model — require different API patterns, no standardized output, become unmaintained quickly, often need API keys

Why this wins: Dedicated CLI specifically for side-by-side comparison of local Ollama models with one command; sends identical prompt to all configured models automatically; outputs both Markdown (human-readable table) and JSON (machine-readable); configurable OpenAI-compatible endpoints for flexibility; zero API keys required — works entirely local; 30-second setup vs. 10+ minutes per comparison; focused purpose vs. heavy frameworks like LangChain.
VERDICT: BUILD