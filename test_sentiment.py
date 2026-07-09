"""Smoke test: VADER scores clearly positive/negative headlines correctly. Run: python test_sentiment.py"""
from sentiment import score_headline


def demo():
    # ponytail: VADER is a general-purpose lexicon, not finance-tuned — it misses
    # jargon like "beats expectations"/"raises guidance" (no emotional words in
    # its dictionary). Swap in a finance lexicon (e.g. Loughran-McDonald) if
    # headline wording skews toward analyst-speak rather than plain language.
    positive = score_headline("Apple shares surge on strong quarterly profit and upbeat outlook")
    negative = score_headline("Apple stock downgraded on weak iPhone sales outlook")
    assert positive > 0, f"expected positive score, got {positive}"
    assert negative < 0, f"expected negative score, got {negative}"
    print(f"OK: positive={positive:.3f}, negative={negative:.3f}")


if __name__ == "__main__":
    demo()
