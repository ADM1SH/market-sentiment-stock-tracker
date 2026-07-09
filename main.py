"""Daily pipeline: scrape headlines -> score sentiment -> correlate with price -> chart.

Usage: python main.py AAPL
"""
import sys

import matplotlib.pyplot as plt

from correlate import correlate
from scrape_news import fetch_headlines
from sentiment import score_headlines


def run(ticker: str):
    headlines = fetch_headlines(ticker)
    scored = score_headlines(headlines)
    merged, corr = correlate(scored, ticker)

    print(f"\n{ticker}: {len(scored)} headlines, avg sentiment {sum(h['sentiment'] for h in scored)/len(scored):.3f}")
    print(f"Correlation(sentiment, next-day price change) = {corr:.3f}" if corr == corr else "Not enough overlapping days to correlate")

    if len(merged) > 1:
        fig, ax1 = plt.subplots(figsize=(9, 4))
        ax1.plot(merged["date"], merged["sentiment"], color="tab:blue", marker="o", label="Sentiment")
        ax1.set_ylabel("Avg. sentiment", color="tab:blue")
        ax2 = ax1.twinx()
        ax2.plot(merged["date"], merged["pct_change"], color="tab:red", marker="x", label="Price % change")
        ax2.set_ylabel("Price % change", color="tab:red")
        plt.title(f"{ticker}: headline sentiment vs. price movement")
        fig.tight_layout()
        fig.savefig(f"output/{ticker}_sentiment_vs_price.png")
        print(f"Chart saved to output/{ticker}_sentiment_vs_price.png")


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else "AAPL")
