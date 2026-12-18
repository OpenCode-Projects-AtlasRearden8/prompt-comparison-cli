"""Compares model responses side-by-side."""

from __future__ import annotations

from dataclasses import dataclass, field

from .client import ModelConfig, ModelResponse, LLMClient


@dataclass
class ComparisonResult:
    """Result of comparing multiple models on one prompt."""

    prompt: str
    responses: list[ModelResponse] = field(default_factory=list)

    @property
    def successful(self) -> list[ModelResponse]:
        return [r for r in self.responses if r.error is None]

    @property
    def failed(self) -> list[ModelResponse]:
        return [r for r in self.responses if r.error is not None]


class Comparator:
    """Orchestrates calling multiple models and collecting results."""

    def __init__(self, client: LLMClient | None = None) -> None:
        self.client = client or LLMClient()

    def compare(self, prompt: str, configs: list[ModelConfig]) -> ComparisonResult:
        responses = self.client.call_many(configs, prompt)
        return ComparisonResult(prompt=prompt, responses=responses)