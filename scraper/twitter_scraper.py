import snscrape.modules.twitter as sntwitter
import pandas as pd
from datetime import datetime

def scrape_twitter(query, limit=100):
    data = []

    try:
        for i, tweet in enumerate(
            sntwitter.TwitterSearchScraper(query).get_items()
        ):
            if i >= limit:
                break

            data.append({
                "text": tweet.content,
                "source": "twitter",
                "timestamp": tweet.date
            })

    except Exception as e:
        print("⚠️ Twitter scraping failed:", e)
        print("⚠️ Continuing without Twitter data...")

    if data:
        df = pd.DataFrame(data)
        df.to_csv("data/raw/twitter_data.csv", index=False)
        print(f"Saved {len(df)} tweets")
    else:
        print("No Twitter data collected.")

if __name__ == "__main__":
    scrape_twitter("AI", limit=100)
