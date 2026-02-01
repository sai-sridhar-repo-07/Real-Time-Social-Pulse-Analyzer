import time
import pandas as pd
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

def scrape_dynamic():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.get("https://quotes.toscrape.com/js/")
    time.sleep(5)

    quotes = driver.find_elements(By.CLASS_NAME, "quote")

    data = []
    for q in quotes:
        text = q.find_element(By.CLASS_NAME, "text").text
        data.append({
            "text": text,
            "source": "selenium_dynamic",
            "timestamp": datetime.utcnow()
        })

    driver.quit()

    df = pd.DataFrame(data)
    df.to_csv("data/raw/selenium_data.csv", index=False)
    print(f"Saved {len(df)} records")

if __name__ == "__main__":
    scrape_dynamic()
