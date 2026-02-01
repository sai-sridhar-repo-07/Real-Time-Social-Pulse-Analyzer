import joblib

MODEL_PATH = "models/artifacts/sentiment_baseline.pkl"
model = joblib.load(MODEL_PATH)

NEGATIVE_TRIGGERS = {
    "terrible", "awful", "worst", "hate",
    "scam", "crash", "broken", "expensive"
}

POSITIVE_TRIGGERS = {
    "amazing", "excellent", "love", "perfect", "awesome"
}

def predict_sentiment(text: str):
    tokens = set(text.split())

    if tokens & NEGATIVE_TRIGGERS:
        return "negative"
    if tokens & POSITIVE_TRIGGERS:
        return "positive"

    return model.predict([text])[0]
