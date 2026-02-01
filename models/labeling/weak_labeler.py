import pandas as pd

POSITIVE_WORDS = {
    "good": 1, "great": 2, "excellent": 3, "amazing": 3, "love": 3,
    "awesome": 2, "best": 2, "happy": 2, "satisfied": 2,
    "perfect": 3, "nice": 1
}

NEGATIVE_WORDS = {
    "bad": 1, "terrible": 3, "worst": 3, "poor": 2, "hate": 3,
    "awful": 3, "sad": 2, "angry": 2, "disappointed": 3,
    "problem": 1, "issue": 1, "expensive": 2
}

def label_text(text: str):
    score = 0
    for word in text.split():
        score += POSITIVE_WORDS.get(word, 0)
        score -= NEGATIVE_WORDS.get(word, 0)

    if score >= 1:
        return "positive"
    elif score <= -1:
        return "negative"
    else:
        return "neutral"



def weak_label_dataset():
    df = pd.read_csv("data/clean_data.csv")
    df["label"] = df["clean_text"].apply(label_text)

    print(df["label"].value_counts())
    df.to_csv("data/labeled_data.csv", index=False)
    print("✅ Improved weak labeling complete")


if __name__ == "__main__":
    weak_label_dataset()
