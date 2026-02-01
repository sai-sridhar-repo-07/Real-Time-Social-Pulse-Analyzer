from models.deep_learning.inference import predict_sentiment_lstm
from models.baseline.inference import predict_sentiment as predict_sentiment_baseline

SHORT_TEXT_LEN = 3  # words

# inference_router.py

def predict_sentiment(text: str) -> str:
    # 1️⃣ Baseline catches strong polarity
    base = predict_sentiment_baseline(text)
    if base in ("positive", "negative"):
        return base

    # 2️⃣ LSTM handles context / neutrality
    return predict_sentiment_lstm(text)

