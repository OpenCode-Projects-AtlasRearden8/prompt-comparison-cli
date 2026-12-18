"""Tests for prompt_compare.comparator"""

from unittest.mock import MagicMock

import pytest

from prompt_compare.client import ModelConfig, ModelResponse
from prompt_compare.comparator import Comparator, ComparisonResult


def test_comparator_collects_responses():
    configs = [
        ModelConfig(name="m1", endpoint="http://a:11434/api/generate", model="llama3"),
        ModelConfig(name="m2", endpoint="http://b:11434/api/generate", model="mixtral"),
    ]
    client = MagicMock()
    client.call_many.return_value = [
        ModelResponse(name="m1", model="llama3", endpoint="http://a:11434/api/generate", output="hello"),
        ModelResponse(name="m2", model="mixtral", endpoint="http://b:11434/api/generate", output="world"),
    ]
    comparator = Comparator(client=client)
    result = comparator.compare("test prompt", configs)

    assert result.prompt == "test prompt"
    assert len(result.responses) == 2
    assert len(result.successful) == 2
    assert len(result.failed) == 0
    client.call_many.assert_called_once_with(configs, "test prompt")


def test_comparator_separates_success_and_failure():
    configs = [
        ModelConfig(name="m1", endpoint="http://a:11434/api/generate", model="llama3"),
        ModelConfig(name="m2", endpoint="http://b:11434/api/generate", model="mixtral"),
    ]
    client = MagicMock()
    client.call_many.return_value = [
        ModelResponse(name="m1", model="llama3", endpoint="http://a:11434/api/generate", output="ok"),
        ModelResponse(name="m2", model="mixtral", endpoint="http://b:11434/api/generate", output="", error="timeout"),
    ]
    comparator = Comparator(client=client)
    result = comparator.compare("prompt", configs)

    assert len(result.successful) == 1
    assert len(result.failed) == 1
    assert result.failed[0].name == "m2"


def test_comparison_result_properties():
    responses = [
        ModelResponse(name="a", model="m1", endpoint="http://x", output="hi"),
        ModelResponse(name="b", model="m2", endpoint="http://y", output="", error="fail"),
    ]
    result = ComparisonResult(prompt="p", responses=responses)
    assert len(result.successful) == 1
    assert len(result.failed) == 1