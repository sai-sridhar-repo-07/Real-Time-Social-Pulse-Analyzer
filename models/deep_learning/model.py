from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import (
    Embedding,
    LSTM,
    Dense,
    Dropout
)

MAX_VOCAB = 10000   # must match tokenizer
MAX_LEN = 50        # must match padding length
EMBED_DIM = 128     # size of word vectors


def build_lstm_model():
    model = Sequential()

    # 1️⃣ Embedding Layer
    model.add(
        Embedding(
            input_dim=MAX_VOCAB,
            output_dim=EMBED_DIM,
            input_length=MAX_LEN
        )
    )

    # 2️⃣ LSTM Layer (memory)
    model.add(
        LSTM(
            units=128,
            return_sequences=False
        )
    )

    # 3️⃣ Dropout (prevent overfitting)
    model.add(Dropout(0.3))

    # 4️⃣ Output Layer
    model.add(
        Dense(
            units=3,            # negative, neutral, positive
            activation="softmax"
        )
    )

    # Compile model
    model.compile(
    loss="sparse_categorical_crossentropy",
    optimizer="adam",
    metrics=["accuracy"]
)


    return model
