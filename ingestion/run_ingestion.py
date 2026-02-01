from ingestion.loader import load_csv
from ingestion.merger import standardize_df, merge_datasets

RAW_FILES = [
    "reddit_static.csv",
    "reddit_paginated.csv",
    "reddit_comments.csv",
    "news_rss.csv",
    "product_reviews.csv",
    "selenium_data.csv",
    "twitter_data.csv"  # optional
]

def run_ingestion():
    dataframes = []

    for file in RAW_FILES:
        df = load_csv(file)
        if df is None:
            continue

        try:
            df_clean = standardize_df(df)
            dataframes.append(df_clean)
            print(f"✔ Processed {file}: {len(df_clean)} rows")
        except Exception as e:
            print(f"❌ Failed processing {file}: {e}")

    if not dataframes:
        print("❌ No data to merge")
        return

    merged_df = merge_datasets(dataframes)
    merged_df.to_csv("data/clean_data.csv", index=False)

    print("✅ Ingestion complete")
    print(f"📊 Total clean records: {len(merged_df)}")


if __name__ == "__main__":
    run_ingestion()
