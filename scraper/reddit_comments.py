import requests
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime
from scraper.utils import get_headers, polite_sleep

BASE_URL = "https://old.reddit.com/r/technology/comments/"

def scrape_comments(post_limit=3):
    data = []

    # Get subreddit page
    response = requests.get(
        "https://old.reddit.com/r/technology/",
        headers=get_headers()
    )
    soup = BeautifulSoup(response.text, "html.parser")

    posts = soup.find_all("div", class_="thing")[:post_limit]

    for post in posts:
        post_url = post.get("data-permalink")
        if not post_url:
            continue

        full_url = "https://old.reddit.com" + post_url
        post_page = requests.get(full_url, headers=get_headers())
        post_soup = BeautifulSoup(post_page.text, "html.parser")

        comments = post_soup.find_all("div", class_="md")

        for comment in comments:
            text = comment.get_text(strip=True)
            if len(text) > 20:
                data.append({
                    "text": text,
                    "source": "reddit_comments",
                    "timestamp": datetime.utcnow()
                })

        polite_sleep()

    df = pd.DataFrame(data)
    df.to_csv("data/raw/reddit_comments.csv", index=False)
    print(f"Saved {len(df)} comments")

if __name__ == "__main__":
    scrape_comments(post_limit=5)
