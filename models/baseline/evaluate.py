import pandas as pd
import joblib
from sklearn.metrics import classification_report

def evaluate():
    df = pd.read_csv("data/labeled_data.csv")
    model = joblib.load("models/artifacts/sentiment_baseline.pkl")

    y_true = df["label"]
    y_pred = model.predict(df["clean_text"])

    print(classification_report(y_true, y_pred))


if __name__ == "__main__":
    evaluate()
