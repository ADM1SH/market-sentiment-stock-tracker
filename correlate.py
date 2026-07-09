"""Join daily average headline sentiment with daily stock price % change and
compute the correlation between the two."""
import pandas as pd
import yfinance as yf


def daily_sentiment(scored_headlines: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame(scored_headlines)
    df["date"] = pd.to_datetime(df["published"], utc=True, format="mixed").dt.date
    return df.groupby("date")["sentiment"].mean().reset_index()


def daily_price_change(ticker: str, period: str = "1mo") -> pd.DataFrame:
    prices = yf.Ticker(ticker).history(period=period)
    prices = prices.reset_index()
    prices["date"] = prices["Date"].dt.date
    prices["pct_change"] = prices["Close"].pct_change()
    return prices[["date", "Close", "pct_change"]]


def correlate(scored_headlines: list[dict], ticker: str) -> tuple[pd.DataFrame, float]:
    sentiment_df = daily_sentiment(scored_headlines)
    price_df = daily_price_change(ticker)
    merged = sentiment_df.merge(price_df, on="date", how="inner").dropna()
    corr = merged["sentiment"].corr(merged["pct_change"]) if len(merged) > 1 else float("nan")
    return merged, corr
