"""Clean the scraped tenant data and build the report figures."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_PATH = BASE_DIR / "data" / "raw" / "shops.csv"
CLEAN_PATH = BASE_DIR / "data" / "clean" / "shops_cleaned.csv"
MAPPING_PATH = BASE_DIR / "category_mapping.json"
FIGURE_DIR = BASE_DIR / "report" / "figures"

MISSING_CATEGORY_FILL = {
    "GABRiEL": "Fashion",
    "GOPIZZA": "Food & Beverage",
    "I Miss You": "Fashion",
    "INSTA360": "Digital Lifestyle",
    "MORA Inspired Korean Dining": "Food & Beverage",
    "My Little Herbal Tea": "Food & Beverage",
    "O.C.E": "Home & Living",
    "PEAKFLOW": "Health & Beauty",
    "Redone Mobile": "Services",
    "Rule One Protein": "Health & Beauty",
    "Signature Market": "Food & Beverage",
    "T Brand & Accessories": "Digital Lifestyle",
}


def clean_data(raw):
    raw_rows = len(raw)

    missing = raw["category"].isna()
    raw.loc[missing, "category"] = (
        raw.loc[missing, "shop_name"].str.strip().map(MISSING_CATEGORY_FILL)
    )
    raw["normalized_shop"] = raw["shop_name"].str.strip().str.title()

    shop_to_cats = {}
    for _, row in raw.iterrows():
        category = row["category"]
        if pd.isna(category):
            continue

        cats = [c.strip() for c in str(category).split("|") if c.strip()]
        shop_to_cats.setdefault(row["normalized_shop"], set()).update(cats)

    master_category_map = {
        shop: "| ".join(sorted(cats)) for shop, cats in shop_to_cats.items()
    }
    raw["category"] = raw["normalized_shop"].map(master_category_map)

    category_mapping = json.loads(MAPPING_PATH.read_text(encoding="utf-8"))

    def standardise(category_string):
        categories = set()
        for part in str(category_string).split("|"):
            cleaned = part.strip()
            if not cleaned:
                continue

            standard_name = category_mapping.get(cleaned, cleaned)
            if standard_name:
                categories.add(standard_name)

        return "| ".join(sorted(categories))

    raw["category"] = raw["category"].apply(standardise)
    raw = raw[raw["category"].str.len() > 0]
    raw = (
        raw.drop_duplicates(subset=["mall_name", "normalized_shop"])
        .drop(columns=["normalized_shop"])
        .reset_index(drop=True)
    )

    print(f"Raw rows: {raw_rows}")
    print(f"Clean rows: {len(raw)}")
    print("Rows per mall:")
    print(raw.groupby("mall_name").size().to_string())
    return raw


def plot_portfolio_scale(df):
    mall_counts = (
        df.groupby("mall_name")
        .size()
        .reset_index(name="total_shops")
        .sort_values("total_shops", ascending=True)
    )

    plt.figure(figsize=(10, 3.2))
    ax = sns.barplot(
        data=mall_counts,
        y="mall_name",
        x="total_shops",
        hue="mall_name",
        palette="Blues_r",
        legend=False,
    )

    for patch in ax.patches:
        width = patch.get_width()
        if width > 0:
            ax.annotate(
                f"{int(width)}",
                (width, patch.get_y() + patch.get_height() / 2),
                ha="left",
                va="center",
                xytext=(5, 0),
                textcoords="offset points",
                fontsize=11,
            )

    plt.title(
        "Overall Portfolio Scale Comparison",
        fontsize=16,
        fontweight="bold",
        pad=12,
    )
    plt.xlabel("Total number of stores")
    plt.ylabel("Mall")
    plt.tight_layout()
    plt.savefig(
        FIGURE_DIR / "figure_1_portfolio_scale.png",
        dpi=200,
        bbox_inches="tight",
    )
    plt.close()


def plot_category_mix(df_exploded):
    category_order = df_exploded["category_list"].value_counts().index

    plt.figure(figsize=(14, 9))
    ax = sns.countplot(
        data=df_exploded,
        x="category_list",
        hue="mall_name",
        order=category_order,
        palette="deep",
    )

    for patch in ax.patches:
        height = patch.get_height()
        if height > 0:
            ax.annotate(
                f"{int(height)}",
                (patch.get_x() + patch.get_width() / 2, height),
                ha="center",
                va="bottom",
                xytext=(0, 3),
                textcoords="offset points",
                fontsize=9,
            )

    plt.title(
        "Comparative Retail Category Mix Across Malls",
        fontsize=16,
        fontweight="bold",
        pad=12,
    )
    plt.xlabel("Retail category")
    plt.ylabel("Number of stores")
    plt.xticks(rotation=30, ha="right")
    plt.legend(title="Mall", loc="upper right")
    plt.tight_layout()
    plt.savefig(
        FIGURE_DIR / "figure_2_category_mix.png",
        dpi=200,
        bbox_inches="tight",
    )
    plt.close()


def plot_category_saturation(df_exploded):
    category_counts = (
        df_exploded["category_list"]
        .value_counts()
        .rename_axis("category")
        .reset_index(name="total_count")
    )

    plt.figure(figsize=(12, 6))
    ax = sns.barplot(
        data=category_counts,
        x="category",
        y="total_count",
        hue="category",
        palette="crest",
        legend=False,
    )

    for patch in ax.patches:
        height = patch.get_height()
        if height > 0:
            ax.annotate(
                f"{int(height)}",
                (patch.get_x() + patch.get_width() / 2, height),
                ha="center",
                va="bottom",
                xytext=(0, 3),
                textcoords="offset points",
                fontsize=10,
            )

    plt.title(
        "Market Dominance & Category Saturation",
        fontsize=16,
        fontweight="bold",
        pad=12,
    )
    plt.xlabel("Retail category")
    plt.ylabel("Total store count")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(
        FIGURE_DIR / "figure_3_category_saturation.png",
        dpi=200,
        bbox_inches="tight",
    )
    plt.close()


def main():
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)

    df = clean_data(pd.read_csv(RAW_PATH))
    df.to_csv(CLEAN_PATH, index=False)

    df_exploded = (
        df.assign(category_list=df["category"].str.split("| ", regex=False))
        .explode("category_list")
    )
    df_exploded["category_list"] = df_exploded["category_list"].str.strip()
    df_exploded = df_exploded[df_exploded["category_list"].ne("")]

    plot_portfolio_scale(df)
    plot_category_mix(df_exploded)
    plot_category_saturation(df_exploded)
    print(f"Saved 3 figures to {FIGURE_DIR}")


if __name__ == "__main__":
    main()
