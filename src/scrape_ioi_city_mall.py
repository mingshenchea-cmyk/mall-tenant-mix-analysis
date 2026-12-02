"""Scrape the IOI City Mall tenant directory into data/raw/shops.csv."""

import csv
from pathlib import Path

import requests
from bs4 import BeautifulSoup

URL = "https://www.ioicitymall.com.my/?cat=36&tenantlist=full"
MALL_NAME = "IOI City Mall"
OUTPUT = Path(__file__).resolve().parents[1] / "data" / "raw" / "shops.csv"


def scrape():
    response = requests.get(
        URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=15
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    rows = []

    for section in soup.select(".toggle-primary section.toggle"):
        label = section.find("label", recursive=False)
        if not label:
            continue

        category = label.get_text(strip=True)
        for shop in section.select("ul.list-fulltenant a"):
            shop_name = shop.get_text(strip=True)
            if shop_name:
                rows.append([MALL_NAME, category, shop_name])

    return rows


if __name__ == "__main__":
    rows = scrape()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT, mode="w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["mall_name", "category", "shop_name"])
        writer.writerows(rows)

    print(f"Saved {len(rows)} {MALL_NAME} shops to {OUTPUT}")
