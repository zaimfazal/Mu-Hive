"""A single unresponsive page must not freeze the whole daily run.

The scraper fans out with ``asyncio.gather``; a page whose Playwright/Firecrawl
call never returns used to block the stage (and the workflow) forever.
"""

import asyncio
from unittest.mock import patch

from src.scraping import scraper_agent


def test_bounded_scrape_returns_none_when_scrape_hangs():
    async def hang(url, browser=None):
        await asyncio.sleep(30)

    with patch.object(scraper_agent, "scrape_url", hang), patch.object(
        scraper_agent, "SCRAPE_BUDGET", 0.01
    ):
        assert asyncio.run(scraper_agent._bounded_scrape("https://example.com")) is None


def test_bounded_scrape_passes_result_through():
    async def ok(url, browser=None):
        return {"text": "hello", "layer": "L1"}

    with patch.object(scraper_agent, "scrape_url", ok):
        result = asyncio.run(scraper_agent._bounded_scrape("https://example.com"))

    assert result == {"text": "hello", "layer": "L1"}
