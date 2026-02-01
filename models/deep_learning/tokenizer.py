import pickle
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
import pandas as pd

MAX_VOCAB = 10000
MAX_LEN = 50

def train_tokenizer():
    df = pd.read_csv("data/labeled_data.csv")

    tokenizer = Tokenizer(
        num_words=MAX_VOCAB,
        oov_token="<OOV>"
    )

    tokenizer.fit_on_texts(df["clean_text"])

    with open("models/artifacts/tokenizer.pkl", "wb") as f:
        pickle.dump(tokenizer, f)

    print("✅ Tokenizer trained & saved")


def load_tokenizer():
    with open("models/artifacts/tokenizer.pkl", "rb") as f:
        return pickle.load(f)


def texts_to_padded_sequences(texts):
    tokenizer = load_tokenizer()
    sequences = tokenizer.texts_to_sequences(texts)
    return pad_sequences(sequences, maxlen=MAX_LEN, padding="post")


if __name__ == "__main__":
    train_tokenizer()

