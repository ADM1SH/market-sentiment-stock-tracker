"""Scrape daily financial headlines for a ticker from Yahoo Finance's public RSS feed.

Falls back to a bundled sample if the network is unavailable or the feed is
empty, so the rest of the pipeline always has something to run on.
"""
from datetime import datetime, timezone

import requests
from bs4 import BeautifulSoup

RSS_URL = "https://feeds.finance.yahoo.com/rss/2.0/headline"
FALLBACK_FILE = "data/sample_headlines.json"


def fetch_headlines(ticker: str, limit: int = 20) -> list[dict]:
    try:
        resp = requests.get(RSS_URL, params={"s": ticker, "region": "US", "lang": "en-US"}, timeout=10)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.content, "xml")
        items = soup.find_all("item")[:limit]
        if not items:
            raise ValueError("empty feed")
        headlines = []
        for item in items:
            pub_date = item.find("pubDate")
            headlines.append({
                "ticker": ticker,
                "headline": item.find("title").text.strip(),
                "published": pub_date.text.strip() if pub_date else datetime.now(timezone.utc).isoformat(),
            })
        return headlines
    except Exception as exc:  # network down, feed blocked, parsing hiccup, etc.
        print(f"[scrape_news] live fetch failed ({exc}); using bundled sample headlines")
        return _load_fallback(ticker)


def _load_fallback(ticker: str) -> list[dict]:
    import json
    with open(FALLBACK_FILE) as f:
        sample = json.load(f)
    return [h for h in sample if h["ticker"] == ticker] or sample


if __name__ == "__main__":
    for h in fetch_headlines("AAPL"):
        print(h["published"], "-", h["headline"])
