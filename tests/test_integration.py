"""Integration test: real HTTP server + real client = end-to-end test."""

import http.server
import json
import threading
import time

import pytest

from prompt_compare.client import LLMClient, ModelConfig, ModelResponse


class _Handler(http.server.BaseHTTPRequestHandler):
    """Minimal handler that returns JSON responses for Ollama-style calls."""

    def do_POST(self) -> None:  # noqa: N802
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length)

        # Accept /api/generate (Ollama) or /v1/chat/completions (OpenAI-compat)
        path = self.path

        if path == "/api/generate":
            try:
                data = json.loads(body.decode("utf-8"))
                prompt = data.get("prompt", "")
                # Echo the prompt back as "response"
                resp = json.dumps({"response": f"Echo: {prompt}"}).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(resp)
            except json.JSONDecodeError:
                self.send_response(400)
                self.end_headers()
        elif path == "/v1/chat/completions":
            try:
                data = json.loads(body.decode("utf-8"))
                msg = data.get("messages", [{}])[0].get("content", "")
                resp = json.dumps(
                    {"choices": [{"message": {"content": f"Chat echo: {msg}"}}]}
                ).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(resp)
            except json.JSONDecodeError:
                self.send_response(400)
                self.end_headers()
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):  # noqa: A002
        # Suppress default request logging to keep test output clean
        pass


def _start_server(host: str = "127.0.0.1", port: int = 0) -> tuple[str, int]:
    """Start a fake HTTP server and return (host, port)."""
    server = http.server.HTTPServer((host, port), _Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    time.sleep(0.1)  # give the server a moment to bind
    return server.server_address


def test_client_integration_ollama_endpoint():
    """Test LLMClient against a real local HTTP server (Ollama-style)."""
    host, port = _start_server()
    endpoint = f"http://{host}:{port}/api/generate"

    config = ModelConfig(
        name="test-ollama",
        endpoint=endpoint,
        model="llama3:8b",
        provider="ollama",
    )

    client = LLMClient()
    result = client.call(config, "Say hello")

    assert result.output == "Echo: Say hello"
    assert result.error is None
    assert result.latency_ms is not None and result.latency_ms >= 0


def test_client_integration_openai_endpoint():
    """Test LLMClient against a real local HTTP server (OpenAI-compatible)."""
    host, port = _start_server()
    endpoint = f"http://{host}:{port}/v1/chat/completions"

    config = ModelConfig(
        name="test-openai",
        endpoint=endpoint,
        model="gpt-3.5-turbo",
        provider="openai",
    )

    client = LLMClient()
    result = client.call(config, "Say hi")

    assert result.output == "Chat echo: Say hi"
    assert result.error is None
    assert result.latency_ms is not None and result.latency_ms >= 0