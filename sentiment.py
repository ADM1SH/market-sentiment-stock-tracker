"""VADER sentiment scoring for headlines. VADER is tuned for short, informal text
(headlines/tweets) and needs no training data or GPU, unlike a Hugging Face model."""
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

try:
    _analyzer = SentimentIntensityAnalyzer()
except LookupError:
    nltk.download("vader_lexicon", quiet=True)
    _analyzer = SentimentIntensityAnalyzer()


def score_headline(text: str) -> float:
    """Compound sentiment score in [-1, 1]; positive = bullish tone."""
    return _analyzer.polarity_scores(text)["compound"]


def score_headlines(headlines: list[dict]) -> list[dict]:
    return [{**h, "sentiment": score_headline(h["headline"])} for h in headlines]


if __name__ == "__main__":
    for text in ["Apple beats earnings expectations, raises guidance",
                 "Apple stock downgraded on weak iPhone sales outlook"]:
        print(f"{score_headline(text): .3f}  {text}")
