import numpy as np
import tensorflow as tf
from models.deep_learning.tokenizer import texts_to_padded_sequences
from preprocessing.pipeline import preprocess_text

LABEL_MAP = {
    0: "negative",
    1: "neutral",
    2: "positive"
}

# Load model ONCE
model = tf.keras.models.load_model(
    "models/artifacts/lstm_sentiment_model.keras"
)

def predict_sentiment_lstm(text: str) -> str:
    # 🔥 APPLY SAME PREPROCESSING AS TRAINING
    clean_text = preprocess_text(text)

    seq = texts_to_padded_sequences([clean_text])
    preds = model.predict(seq, verbose=0)

    label_id = int(np.argmax(preds, axis=1)[0])
    return LABEL_MAP[label_id]
