"""Shared test defaults.

The unit suite runs against the shared Supabase ledger, so a morning
production run (or a local pipeline run) can exhaust today's Groq budget and
flip every LLM test into "quota blocked". Give the tests headroom instead:
they assert batching/retry behaviour, not today's spend.
"""

import re

import pytest

_TPD_HEADROOM = "100000000"
_MODELS = ("openai/gpt-oss-20b",)  # the configured bulk model


@pytest.fixture(autouse=True)
def _disable_daily_quota(monkeypatch):
    for model in _MODELS:
        suffix = re.sub(r"[^A-Z0-9]+", "_", model.upper()).strip("_")
        monkeypatch.setenv(f"GROQ_TPD_LIMIT_{suffix}", _TPD_HEADROOM)
