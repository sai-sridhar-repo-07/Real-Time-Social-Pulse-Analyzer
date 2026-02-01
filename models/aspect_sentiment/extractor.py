import spacy
from models.aspect_sentiment.aspects import ASPECT_KEYWORDS
from models.aspect_sentiment.sentiment import get_local_sentiment

nlp = spacy.load("en_core_web_sm")

WINDOW = 3  # words around aspect


def extract_aspect_sentiment(text: str):
    doc = nlp(text.lower())
    results = {}

    tokens = [t.text for t in doc]

    for aspect, keywords in ASPECT_KEYWORDS.items():
        for i, token in enumerate(tokens):
            if token in keywords:
                start = max(0, i - WINDOW)
                end = min(len(tokens), i + WINDOW + 1)

                context = tokens[start:end]
                sentiment = get_local_sentiment(context)

                results[aspect] = sentiment

    return results
