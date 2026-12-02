"""Scrape the Sunway Pyramid tenant API into data/raw/shops.csv."""

import csv
from pathlib import Path

import requests

URL = "https://www.sunwaypyramid.com/api/directory/live/v1/public/shops/list-paged"
MALL_NAME = "Sunway Pyramid"
OUTPUT = Path(__file__).resolve().parents[1] / "data" / "raw" / "shops.csv"


def scrape():
    headers = {"User-Agent": "Mozilla/5.0"}
    rows = []
    offset = 0
    limit = 100

    while True:
        response = requests.get(
            URL,
            params={"offset": offset, "limit": limit},
            headers=headers,
            timeout=15,
        )
        if response.status_code != 200:
            raise RuntimeError(
                f"Failed to fetch at offset {offset}: HTTP {response.status_code}"
            )

        data = response.json()
        docs = data.get("docs", [])
        if not docs:
            break

        for shop in docs:
            shop_name = shop.get("title")
            category_tree = shop.get("categoryTree", [])
            categories = [
                cat.get("title")
                for cat in category_tree
                if isinstance(cat, dict) and cat.get("title")
            ]
            rows.append([MALL_NAME, "| ".join(categories), shop_name])

        offset += limit
        if offset >= data.get("total", 0):
            break

    return rows


if __name__ == "__main__":
    rows = scrape()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT, mode="a", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    print(f"Added {len(rows)} {MALL_NAME} shops to {OUTPUT}")
