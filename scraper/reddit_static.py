import requests
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime

from scraper.utils import get_headers, polite_sleep

URL = "https://old.reddit.com/r/technology/"

def scrape_static():
    response = requests.get(URL, headers=get_headers())
    soup = BeautifulSoup(response.text, "html.parser")

    posts = soup.find_all("div", class_="thing")
    data = []

    for post in posts:
        title = post.find("a", class_="title")
        if title:
            data.append({
                "text": title.get_text(strip=True),
                "source": "reddit_static",
                "timestamp": datetime.utcnow()
            })

    df = pd.DataFrame(data)
    df.to_csv("data/raw/reddit_static.csv", index=False)
    print(f"Saved {len(df)} records")

if __name__ == "__main__":
    scrape_static()
