"""Tests for CLI argument parsing and orchestration (offline-safe)."""

from unittest.mock import MagicMock, patch

import pytest

from prompt_compare.cli import load_config, main


def test_main_invokes_comparator_and_prints_markdown():
    fake_result = MagicMock()
    fake_result.failed = []

    with patch("prompt_compare.cli.Comparator") as mock_comp, patch(
        "prompt_compare.cli.to_markdown", return_value="# output"
    ) as mock_md:
        mock_comp.return_value.compare.return_value = fake_result
        exit_code = main(
            ["Say hi", "--model", "m1", "http://a:11434/api/generate", "llama3"]
        )
        mock_comp.return_value.compare.assert_called_once()
        mock_md.assert_called_once_with(fake_result)
        assert exit_code == 0


def test_main_returns_nonzero_on_failures():
    fake_result = MagicMock()
    fake_result.failed = [MagicMock()]

    with patch("prompt_compare.cli.Comparator") as mock_comp, patch(
        "prompt_compare.cli.to_markdown", return_value="# output"
    ):
        mock_comp.return_value.compare.return_value = fake_result
        exit_code = main(
            ["Say hi", "--model", "m1", "http://a:11434/api/generate", "llama3"]
        )
        assert exit_code == 1


def test_main_requires_at_least_one_model():
    with pytest.raises(SystemExit):
        main(["Say hi"])


def test_load_config_from_json(tmp_path):
    config_file = tmp_path / "config.json"
    config_file.write_text(
        json.dumps(
            {
                "models": [
                    {
                        "name": "llama3",
                        "endpoint": "http://localhost:11434/api/generate",
                        "model": "llama3:8b",
                        "provider": "ollama",
                    }
                ]
            }
        )
    )
    configs = load_config(str(config_file))
    assert len(configs) == 1
    assert configs[0].name == "llama3"
    assert configs[0].provider == "ollama"


import json  # noqa: E402