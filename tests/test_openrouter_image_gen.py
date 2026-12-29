"""Attribution headers sent by scripts/openrouter_image_gen.py."""

import sys
from pathlib import Path

import pytest

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import openrouter_image_gen as gen  # noqa: E402


class _Response:
    status_code = 500
    text = "stub failure"


def test_sends_openrouter_attribution_headers(monkeypatch):
    captured = {}

    def fake_post(url, headers, json, timeout):
        captured["headers"] = headers
        return _Response()

    monkeypatch.setenv("OPENROUTER_API_KEY", "test-key")
    monkeypatch.setattr(gen.requests, "post", fake_post)

    with pytest.raises(SystemExit):
        gen.generate_image("model", "prompt", "/tmp/unused.png")

    assert captured["headers"]["HTTP-Referer"] == "https://github.com/duketopceo/a0-plugins"
    assert captured["headers"]["X-Title"] == "a0-openrouter-image-gen"
