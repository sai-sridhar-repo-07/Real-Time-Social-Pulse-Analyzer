import numpy as np
from sklearn.metrics import classification_report
from models.deep_learning.dataset import load_dataset
import tensorflow as tf

LABEL_NAMES = ["negative", "neutral", "positive"]

def evaluate():
    _, X_test, _, y_test = load_dataset()

    model = tf.keras.models.load_model(
    "models/artifacts/lstm_sentiment_model.keras"
    )


    preds = model.predict(X_test)
    y_pred = np.argmax(preds, axis=1)

    print(
        classification_report(
            y_test, y_pred,
            target_names=LABEL_NAMES
        )
    )


if __name__ == "__main__":
    evaluate()
