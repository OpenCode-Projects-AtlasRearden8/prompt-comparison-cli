"""Command-line interface for prompt-comparison-cli."""

from __future__ import annotations

import argparse
import sys

from .client import ModelConfig, LLMClient
from .comparator import Comparator
from .formatter import to_json, to_markdown


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Send the same prompt to multiple local LLMs and compare outputs side-by-side."
    )
    parser.add_argument("prompt", help="The prompt to send to all models")
    parser.add_argument(
        "--model",
        action="append",
        nargs=3,
        metavar=("NAME", "ENDPOINT", "MODEL"),
        help="Add a model: NAME ENDPOINT MODEL (e.g. llama http://localhost:11434/api/generate llama3:8b)",
    )
    parser.add_argument(
        "--config",
        help="Path to a JSON config file with model list",
    )
    parser.add_argument(
        "--format",
        choices=["markdown", "json"],
        default="markdown",
        help="Output format (default: markdown)",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=60,
        help="Request timeout in seconds (default: 60)",
    )
    parser.add_argument(
        "--provider",
        choices=["ollama", "openai"],
        default="ollama",
        help="Backend provider type (default: ollama)",
    )
    return parser


def load_config(path: str) -> list[ModelConfig]:
    import json

    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    models = raw.get("models", [])
    configs: list[ModelConfig] = []
    for entry in models:
        configs.append(
            ModelConfig(
                name=entry["name"],
                endpoint=entry["endpoint"],
                model=entry["model"],
                timeout=entry.get("timeout", 60),
                provider=entry.get("provider", "ollama"),
            )
        )
    return configs


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    configs: list[ModelConfig] = []
    if args.config:
        configs.extend(load_config(args.config))
    if args.model:
        for name, endpoint, model in args.model:
            configs.append(
                ModelConfig(
                    name=name,
                    endpoint=endpoint,
                    model=model,
                    timeout=args.timeout,
                    provider=args.provider,
                )
            )

    if not configs:
        parser.error("At least one model must be specified via --model or --config")

    client = LLMClient(default_timeout=args.timeout)
    comparator = Comparator(client=client)
    result = comparator.compare(args.prompt, configs)

    if args.format == "json":
        print(to_json(result))
    else:
        print(to_markdown(result))

    return 0 if not result.failed else 1


if __name__ == "__main__":
    sys.exit(main())