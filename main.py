"""Daily pipeline: scrape headlines -> score sentiment -> correlate with price -> chart.

Usage: python main.py AAPL
"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt

from correlate import correlate
from scrape_news import fetch_headlines
from sentiment import score_headlines

# ADM UI Kit v3.1.1 "Archive" chart style. The file is next to this script, so the path works from any folder.
plt.style.use(str(Path(__file__).with_name("adm.mplstyle")))

# Kit chart colours, in fixed order.
SENTIMENT_COLOR = "#2D5BC4"  # chart-1
PRICE_COLOR = "#B07D00"      # chart-2


def run(ticker: str):
    headlines = fetch_headlines(ticker)
    scored = score_headlines(headlines)
    merged, corr = correlate(scored, ticker)

    print(f"\n{ticker}: {len(scored)} headlines, avg sentiment {sum(h['sentiment'] for h in scored)/len(scored):.3f}")
    print(f"Correlation(sentiment, next-day price change) = {corr:.3f}" if corr == corr else "Not enough overlapping days to correlate")

    if len(merged) > 1:
        fig, ax1 = plt.subplots(figsize=(9, 4))
        ax1.plot(merged["date"], merged["sentiment"], color=SENTIMENT_COLOR, marker="o", label="Sentiment")
        ax1.set_ylabel("Avg. sentiment")
        ax2 = ax1.twinx()
        ax2.plot(merged["date"], merged["pct_change"], color=PRICE_COLOR, marker="x", label="Price % change")
        ax2.set_ylabel("Price % change")
        ax2.grid(False)  # one grid only, from the left axis
        ax2.spines["right"].set_visible(True)
        plt.title(f"{ticker}: headline sentiment vs. price movement", pad=26)
        # Axis labels stay in text colours, so a legend tells the two lines apart.
        ax1.legend(handles=ax1.get_lines() + ax2.get_lines(), loc="lower left",
                   bbox_to_anchor=(0, 1), ncol=2, borderaxespad=0.2)
        fig.tight_layout()
        fig.savefig(f"output/{ticker}_sentiment_vs_price.png")
        print(f"Chart saved to output/{ticker}_sentiment_vs_price.png")


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else "AAPL")
