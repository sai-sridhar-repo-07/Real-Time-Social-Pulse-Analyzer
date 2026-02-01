import feedparser
import pandas as pd
from datetime import datetime

RSS_FEEDS = {
    "google_news_ai": "https://news.google.com/rss/search?q=artificial+intelligence",
    "google_news_ml": "https://news.google.com/rss/search?q=machine+learning"
}

def scrape_news():
    data = []

    for source, url in RSS_FEEDS.items():
        feed = feedparser.parse(url)

        for entry in feed.entries:
            data.append({
                "text": entry.title,
                "source": source,
                "timestamp": datetime(*entry.published_parsed[:6])
            })

    df = pd.DataFrame(data)
    df.to_csv("data/raw/news_rss.csv", index=False)
    print(f"Saved {len(df)} news headlines")

if __name__ == "__main__":
    scrape_news()
