import pandas as pd
from preprocessing.pipeline import preprocess_text

REQUIRED_COLUMNS = ["text", "source", "timestamp"]

def standardize_df(df):
    # Keep only required columns
    df = df[REQUIRED_COLUMNS]

    # Drop empty text
    df = df.dropna(subset=["text"])

    # Apply preprocessing
    df["clean_text"] = df["text"].apply(preprocess_text)

    # Drop rows where text vanished after cleaning
    df = df[df["clean_text"].str.len() > 2]

    # Reorder columns
    df = df[["clean_text", "source", "timestamp"]]

    return df


def merge_datasets(dfs):
    merged = pd.concat(dfs, ignore_index=True)
    merged.drop_duplicates(subset=["clean_text"], inplace=True)
    return merged
