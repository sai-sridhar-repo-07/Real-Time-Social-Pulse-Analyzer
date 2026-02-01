import numpy as np
from models.deep_learning.inference import predict_sentiment_lstm
from preprocessing.pipeline import preprocess_text
from models.deep_learning.tokenizer import texts_to_padded_sequences
import tensorflow as tf

print("\n===== RAW LSTM SENTIMENT TEST =====\n")

TEST_TEXTS = [
    "battery terrible price high",
    "camera amazing love this phone",
    "ai adoption increases industry",
    "this update completely broke the app and i hate it",
    "excellent performance smooth and reliable experience"
]

for text in TEST_TEXTS:
    sentiment = predict_sentiment_lstm(text)
    print(f"{sentiment.upper():8} | {text}")

print("\n===== DEBUG: PROBABILITIES =====\n")

# Load model explicitly for probability inspection
model = tf.keras.models.load_model(
    "models/artifacts/lstm_sentiment_model.keras"
)

cleaned = [preprocess_text(t) for t in TEST_TEXTS]
seqs = texts_to_padded_sequences(cleaned)
preds = model.predict(seqs, verbose=0)

for text, probs in zip(TEST_TEXTS, preds):
    print(text)
    print("Probabilities [neg, neu, pos]:", np.round(probs, 3))
    print("Predicted:", ["negative", "neutral", "positive"][np.argmax(probs)])
    print()
