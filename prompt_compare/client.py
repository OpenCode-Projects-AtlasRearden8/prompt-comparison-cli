"""HTTP client for calling local LLM backends (Ollama / OpenAI-compatible)."""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any


class LLMClientError(Exception):
    """Raised when an LLM backend call fails."""


@dataclass
class ModelConfig:
    """Configuration for a single model endpoint."""

    name: str
    endpoint: str
    model: str
    timeout: int = 60
    provider: str = "ollama"  # "ollama" or "openai"


@dataclass
class ModelResponse:
    """Response from a single model."""

    name: str
    model: str
    endpoint: str
    output: str
    error: str | None = None
    latency_ms: float | None = None


class LLMClient:
    """Sends prompts to local LLM backends and collects text responses."""

    def __init__(self, default_timeout: int = 60) -> None:
        self.default_timeout = default_timeout

    def call(self, config: ModelConfig, prompt: str) -> ModelResponse:
        """Send a prompt to a single model endpoint and return the response."""
        import time

        start = time.time()
        try:
            if config.provider == "openai":
                payload, headers = self._openai_request(config, prompt)
            else:
                payload, headers = self._ollama_request(config, prompt)

            data = json.dumps(payload).encode("utf-8")
            req = urllib.request.Request(
                config.endpoint,
                data=data,
                headers={**headers, "Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(
                req, timeout=config.timeout or self.default_timeout
            ) as resp:
                body = resp.read().decode("utf-8")

            output = self._extract_text(config.provider, body)
            latency_ms = (time.time() - start) * 1000
            return ModelResponse(
                name=config.name,
                model=config.model,
                endpoint=config.endpoint,
                output=output,
                latency_ms=latency_ms,
            )
        except Exception as exc:  # noqa: BLE001
            latency_ms = (time.time() - start) * 1000
            return ModelResponse(
                name=config.name,
                model=config.model,
                endpoint=config.endpoint,
                output="",
                error=str(exc),
                latency_ms=latency_ms,
            )

    def _ollama_request(self, config: ModelConfig, prompt: str) -> tuple[dict, dict]:
        payload = {
            "model": config.model,
            "prompt": prompt,
            "stream": False,
        }
        headers: dict[str, str] = {}
        return payload, headers

    def _openai_request(self, config: ModelConfig, prompt: str) -> tuple[dict, dict]:
        payload = {
            "model": config.model,
            "messages": [{"role": "user", "content": prompt}],
            "stream": False,
        }
        headers: dict[str, str] = {}
        return payload, headers

    def _extract_text(self, provider: str, body: str) -> str:
        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            return body

        if provider == "openai":
            choices = data.get("choices", [])
            if choices:
                message = choices[0].get("message", {})
                return message.get("content", "")
            return str(data)

        # ollama
        return data.get("response", str(data))

    def call_many(
        self, configs: list[ModelConfig], prompt: str
    ) -> list[ModelResponse]:
        """Send the same prompt to every model config, return all responses."""
        return [self.call(cfg, prompt) for cfg in configs]