"""Tests for prompt_compare.client (offline-safe, no network calls)."""

import json
from unittest.mock import MagicMock, patch

import pytest

from prompt_compare.client import LLMClient, ModelConfig, ModelResponse


def test_client_call_ollama_returns_output():
    config = ModelConfig(
        name="test",
        endpoint="http://localhost:11434/api/generate",
        model="llama3:8b",
        provider="ollama",
    )
    fake_response = MagicMock()
    fake_response.read.return_value = b'{"response": "Hello world"}'
    fake_response.__enter__.return_value = fake_response
    fake_response.__exit__.return_value = False

    client = LLMClient()
    with patch("urllib.request.urlopen", return_value=fake_response):
        result = client.call(config, "Say hello")

    assert result.output == "Hello world"
    assert result.error is None
    assert result.name == "test"
    assert result.latency_ms is not None


def test_client_call_openai_returns_output():
    config = ModelConfig(
        name="test-openai",
        endpoint="http://localhost:8000/v1/chat/completions",
        model="gpt-3.5-turbo",
        provider="openai",
    )
    fake_response = MagicMock()
    fake_response.read.return_value = (
        b'{"choices": [{"message": {"content": "Hi there"}}]}'
    )
    fake_response.__enter__.return_value = fake_response
    fake_response.__exit__.return_value = False

    client = LLMClient()
    with patch("urllib.request.urlopen", return_value=fake_response):
        result = client.call(config, "Say hi")

    assert result.output == "Hi there"
    assert result.error is None


def test_client_call_handles_network_error():
    config = ModelConfig(
        name="test",
        endpoint="http://dead:11434/api/generate",
        model="llama3",
        provider="ollama",
    )
    client = LLMClient()
    with patch("urllib.request.urlopen", side_effect=OSError("connection refused")):
        result = client.call(config, "Say hello")

    assert result.output == ""
    assert result.error is not None
    assert "connection refused" in result.error


def test_client_call_many_returns_all():
    configs = [
        ModelConfig(name="m1", endpoint="http://a:11434/api/generate", model="m1"),
        ModelConfig(name="m2", endpoint="http://b:11434/api/generate", model="m2"),
    ]
    fake_response = MagicMock()
    fake_response.read.return_value = b'{"response": "ok"}'
    fake_response.__enter__.return_value = fake_response
    fake_response.__exit__.return_value = False

    client = LLMClient()
    with patch("urllib.request.urlopen", return_value=fake_response):
        results = client.call_many(configs, "prompt")

    assert len(results) == 2
    assert all(r.output == "ok" for r in results)


def test_model_config_defaults():
    cfg = ModelConfig(name="n", endpoint="http://e", model="m")
    assert cfg.provider == "ollama"
    assert cfg.timeout == 60