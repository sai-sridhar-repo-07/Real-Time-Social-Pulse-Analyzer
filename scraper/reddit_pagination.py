import requests
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime

from scraper.utils import get_headers, polite_sleep

BASE_URL = "https://old.reddit.com/r/technology/"

def scrape_paginated(pages=3):
    data = []
    next_page = BASE_URL

    for page in range(pages):
        print(f"Scraping page {page+1}")
        response = requests.get(next_page, headers=get_headers())
        soup = BeautifulSoup(response.text, "html.parser")

        posts = soup.find_all("div", class_="thing")

        for post in posts:
            title = post.find("a", class_="title")
            if title:
                data.append({
                    "text": title.get_text(strip=True),
                    "source": "reddit_paginated",
                    "timestamp": datetime.utcnow()
                })

        next_btn = soup.find("span", class_="next-button")
        if next_btn:
            next_page = next_btn.find("a")["href"]
        else:
            break

        polite_sleep()

    df = pd.DataFrame(data)
    df.to_csv("data/raw/reddit_paginated.csv", index=False)
    print(f"Saved {len(df)} records")

if __name__ == "__main__":
    scrape_paginated(pages=5)
