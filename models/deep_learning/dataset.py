import pandas as pd
from sklearn.model_selection import train_test_split
from models.deep_learning.tokenizer import texts_to_padded_sequences

LABEL_MAP = {
    "negative": 0,
    "neutral": 1,
    "positive": 2
}

def load_dataset(test_size=0.2):
    df = pd.read_csv("data/labeled_data.csv")

    # Encode labels
    df = df[df["label"].isin(LABEL_MAP)]
    y = df["label"].map(LABEL_MAP).values

    # Convert text to padded sequences
    X = texts_to_padded_sequences(df["clean_text"].tolist())

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=test_size,
        random_state=42,
        stratify=y
    )

    print("✅ Dataset prepared")
    print("Train samples:", len(X_train))
    print("Test samples:", len(X_test))

    return X_train, X_test, y_train, y_test
