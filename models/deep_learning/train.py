import tensorflow as tf
from models.deep_learning.dataset import load_dataset
from models.deep_learning.model import build_lstm_model

EPOCHS = 8
BATCH_SIZE = 32

def train():
    # Load data
    X_train, X_test, y_train, y_test = load_dataset()

    # Build model
    model = build_lstm_model()
    model.summary()

    # Train
    class_weights = {
    0: 3.0,  # negative
    1: 1.0,  # neutral
    2: 3.0   # positive
}

    history = model.fit(
    X_train, y_train,
    validation_data=(X_test, y_test),
    epochs=EPOCHS,
    batch_size=BATCH_SIZE,
    class_weight=class_weights
)


    # Save model
    model.save("models/artifacts/lstm_sentiment_model.keras")

    print("✅ LSTM model saved")

    return history


if __name__ == "__main__":
    train()
