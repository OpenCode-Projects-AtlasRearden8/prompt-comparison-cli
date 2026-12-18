"""Tests for prompt_compare.formatter"""

from prompt_compare.client import ModelConfig, ModelResponse
from prompt_compare.comparator import ComparisonResult
from prompt_compare.formatter import to_json, to_markdown


def test_to_markdown_includes_prompt_and_table():
    responses = [
        ModelResponse(
            name="llama3",
            model="llama3:8b",
            endpoint="http://localhost:11434/api/generate",
            output="The capital of France is Paris.",
            latency_ms=1200.5,
        ),
        ModelResponse(
            name="mixtral",
            model="mixtral:7b",
            endpoint="http://localhost:11434/api/generate",
            output="Paris is the capital of France.",
            latency_ms=950.0,
        ),
    ]
    result = ComparisonResult(prompt="What is the capital of France?", responses=responses)
    md = to_markdown(result)

    assert "# Prompt Comparison Results" in md
    assert "What is the capital of France?" in md
    assert "llama3" in md
    assert "mixtral" in md
    assert "Paris" in md
    assert "|" in md  # table


def test_to_markdown_includes_errors():
    responses = [
        ModelResponse(
            name="bad",
            model="bad:model",
            endpoint="http://dead:11434/api/generate",
            output="",
            error="connection refused",
        ),
    ]
    result = ComparisonResult(prompt="test", responses=responses)
    md = to_markdown(result)

    assert "ERROR" in md
    assert "connection refused" in md


def test_to_json_is_valid_and_complete():
    responses = [
        ModelResponse(
            name="llama3",
            model="llama3:8b",
            endpoint="http://localhost:11434/api/generate",
            output="response text",
            latency_ms=500.0,
        ),
    ]
    result = ComparisonResult(prompt="say hi", responses=responses)
    js = to_json(result)

    import json

    data = json.loads(js)
    assert data["prompt"] == "say hi"
    assert len(data["responses"]) == 1
    assert data["responses"][0]["name"] == "llama3"
    assert data["responses"][0]["output"] == "response text"
    assert data["summary"]["total"] == 1
    assert data["summary"]["successful"] == 1
    assert data["summary"]["failed"] == 0


def test_to_json_handles_errors():
    responses = [
        ModelResponse(
            name="m",
            model="m:1",
            endpoint="http://x",
            output="",
            error="boom",
        ),
    ]
    result = ComparisonResult(prompt="p", responses=responses)
    js = to_json(result)

    import json

    data = json.loads(js)
    assert data["summary"]["failed"] == 1
    assert data["summary"]["successful"] == 0
    assert data["responses"][0]["error"] == "boom"