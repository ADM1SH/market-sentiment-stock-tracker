# Automated Market News Sentiment & Stock Correlation Tracker

Scrapes daily financial headlines for a ticker, scores their sentiment, and
correlates the sentiment with the stock's price movement.

## How it works
- `scrape_news.py` pulls headlines from Yahoo Finance's public RSS feed via
  `requests` + `BeautifulSoup`. If the feed is unreachable it falls back to
  `data/sample_headlines.json` so the pipeline always has data to run on.
- `sentiment.py` scores each headline with NLTK's VADER (built for short,
  informal text — no training or GPU needed).
- `correlate.py` pulls daily close prices via `yfinance`, joins them with the
  daily average sentiment, and computes the Pearson correlation.
- `main.py` wires it together and saves a dual-axis sentiment-vs-price chart
  to `output/`.

## Run it
```bash
pip install -r requirements.txt
python main.py AAPL
python test_sentiment.py   # smoke test for the VADER scoring
```

skipped: Reddit scraping and a scheduler — the pipeline is ticker-parameterized
so a cron job (`0 7 * * * python main.py AAPL`) covers "daily" without adding
a scheduling library; add a PRAW-based source in `scrape_news.py` if Reddit
chatter specifically is needed.
