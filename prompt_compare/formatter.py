"""Output formatters for comparison results (Markdown and JSON)."""

from __future__ import annotations

import json
from typing import Any

from .comparator import ComparisonResult


def to_markdown(result: ComparisonResult) -> str:
    """Render a comparison result as a Markdown side-by-side table."""
    lines: list[str] = []
    lines.append("# Prompt Comparison Results")
    lines.append("")
    lines.append("## Prompt")
    lines.append("")
    lines.append(f"> {result.prompt}")
    lines.append("")
    lines.append("## Results")
    lines.append("")
    lines.append("| Model | Endpoint | Output | Status | Latency |")
    lines.append("|-------|----------|--------|--------|---------|")

    for resp in result.responses:
        safe_output = resp.output.replace("|", "\\|").replace("\n", " ")
        status = "OK" if resp.error is None else "ERROR"
        latency = f"{resp.latency_ms:.0f}ms" if resp.latency_ms is not None else "n/a"
        lines.append(
            f"| {resp.name} ({resp.model}) | {resp.endpoint} | "
            f"{safe_output} | {status} | {latency} |"
        )

    if result.failed:
        lines.append("")
        lines.append("## Errors")
        lines.append("")
        for resp in result.failed:
            lines.append(f"- **{resp.name}**: {resp.error}")

    return "\n".join(lines)


def to_json(result: ComparisonResult) -> str:
    """Render a comparison result as JSON."""
    data: dict[str, Any] = {
        "prompt": result.prompt,
        "responses": [
            {
                "name": r.name,
                "model": r.model,
                "endpoint": r.endpoint,
                "output": r.output,
                "error": r.error,
                "latency_ms": r.latency_ms,
            }
            for r in result.responses
        ],
        "summary": {
            "total": len(result.responses),
            "successful": len(result.successful),
            "failed": len(result.failed),
        },
    }
    return json.dumps(data, indent=2)