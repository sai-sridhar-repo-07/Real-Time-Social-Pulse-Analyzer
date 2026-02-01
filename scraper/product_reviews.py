import requests
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime

URL = "https://www.scrapethissite.com/pages/forms/"

def scrape_reviews():
    response = requests.get(URL)
    soup = BeautifulSoup(response.text, "html.parser")

    reviews = soup.find_all("div", class_="col-md-4")
    data = []

    for review in reviews:
        text = review.get_text(strip=True)
        if len(text) > 30:
            data.append({
                "text": text,
                "source": "product_reviews",
                "timestamp": datetime.utcnow()
            })

    df = pd.DataFrame(data)
    df.to_csv("data/raw/product_reviews.csv", index=False)
    print(f"Saved {len(df)} product reviews")

if __name__ == "__main__":
    scrape_reviews()
