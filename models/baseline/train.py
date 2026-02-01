import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

def train():
    df = pd.read_csv("data/labeled_data.csv")

    X = df["clean_text"]
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(
    max_features=8000,
    ngram_range=(1, 3),      # 🔥 add trigrams
    min_df=2,               # remove ultra-rare noise
    sublinear_tf=True       # dampen frequent neutrals
)),
        ("clf", LogisticRegression(
    max_iter=1000,
    class_weight="balanced"
))

    ])

    pipeline.fit(X_train, y_train)

    joblib.dump(pipeline, "models/artifacts/sentiment_baseline.pkl")
    print("✅ Baseline model trained & saved")


if __name__ == "__main__":
    train()
