POSITIVE_WORDS = {
    "good", "great", "excellent", "amazing", "love",
    "smooth", "fast", "reliable", "perfect", "nice"
}

NEGATIVE_WORDS = {
    "bad", "terrible", "awful", "hate", "slow",
    "poor", "worst", "buggy", "expensive", "drain"
}

def get_local_sentiment(words):
    score = 0
    for w in words:
        if w in POSITIVE_WORDS:
            score += 1
        elif w in NEGATIVE_WORDS:
            score -= 1

    if score > 0:
        return "positive"
    elif score < 0:
        return "negative"
    else:
        return "neutral"
