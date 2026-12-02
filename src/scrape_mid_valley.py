"""Scrape the Mid Valley Megamall tenant directory into data/raw/shops.csv."""

import csv
from pathlib import Path

import requests
from bs4 import BeautifulSoup

URL = "https://www.midvalley.com.my/shop/directory/"
MALL_NAME = "Mid Valley Megamall"
OUTPUT = Path(__file__).resolve().parents[1] / "data" / "raw" / "shops.csv"


def scrape():
    response = requests.get(
        URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=15
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    rows = []

    for item in soup.find_all("li", class_="item"):
        link_tag = item.find("a")
        if not link_tag:
            continue

        shop_name = link_tag.text.strip()
        classes = item.get("class", [])
        categories = [
            cls[1:]
            for cls in classes
            if cls.startswith("c") and cls[1:].isupper()
        ]
        if shop_name:
            rows.append([MALL_NAME, "| ".join(categories), shop_name])

    return rows


if __name__ == "__main__":
    rows = scrape()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT, mode="a", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    print(f"Added {len(rows)} {MALL_NAME} shops to {OUTPUT}")
