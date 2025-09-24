import pandas as pd
import requests
from bs4 import BeautifulSoup
import os
import time

file_path = "SB_publication_PMC.csv"
df = pd.read_csv(file_path)

os.makedirs("scraped_articles", exist_ok=True)

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}

for index, row in df.iterrows():
    url = row["Link"]
    title = row["Title"]

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        article_container = soup.find("div", class_="body main-article-body")

        if article_container:
            article_text = article_container.get_text(separator="\n", strip=True)
        else:
            article_text = soup.get_text(separator="\n", strip=True)  # fallback

        safe_title = "".join(c if c.isalnum() else "_" for c in title)[:60]
        file_name = f"scraped_articles/{safe_title}.txt"
        with open(file_name, "w", encoding="utf-8") as f:
            f.write(article_text)

        print(f"✅ Scraped & saved: {file_name} (chars: {len(article_text)})")
        time.sleep(2)

    except Exception as e:
        print(f"❌ Failed to scrape {url} — {e}")
