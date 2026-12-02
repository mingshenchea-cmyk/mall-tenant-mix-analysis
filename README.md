# Mall Tenant Mix Analysis

## Question

How does the retail tenant mix of IOI City Mall, Sunway Pyramid and Mid Valley
Megamall compare, and which categories dominate each mall?

## Method

1. **Collect** tenant lists with three scripts in `src/`:
   - `scrape_ioi_city_mall.py` parses the IOI City Mall HTML directory.
   - `scrape_sunway_pyramid.py` pages through the Sunway Pyramid public JSON API.
   - `scrape_mid_valley.py` parses the Mid Valley Megamall HTML directory.
   The scripts write 2,132 raw rows to `data/raw/shops.csv`.
2. **Clean** the data in `Assignment Code.ipynb`:
   - normalise shop names and merge categories for the same shop across malls;
   - fill 12 missing Sunway Pyramid categories from the shop type;
   - map naming variants to nine standard categories with
     `category_mapping.json`;
   - remove location-only labels and duplicate mall-shop records.
   The cleaned result is 2,050 stores in `data/clean/shops_cleaned.csv`.
3. **Analyse** store counts and category shares. A multi-category store is
   counted once in each of its categories. The notebook produces the three
   figures in `report/figures/`.

Run the pipeline from the repository root:

```bash
pip install -r requirements.txt
python src/scrape_ioi_city_mall.py
python src/scrape_sunway_pyramid.py
python src/scrape_mid_valley.py
jupyter nbconvert --to notebook --execute --inplace "Assignment Code.ipynb"
```

`Assignment Code.py` is the script export of the executed notebook.

## Key findings

1. **Sunway Pyramid has the largest portfolio.** It has 787 stores (38.4% of
   the 2,050 analysed), ahead of IOI City Mall with 713 (34.8%) and Mid Valley
   Megamall with 550 (26.8%).
2. **Fashion and Food & Beverage anchor every mall.** They account for 647 and
   618 category assignments, or 55.5% of all 2,279 assignments. Their combined
   share is 60.0% at IOI, 57.2% at Sunway and 48.2% at Mid Valley.
3. **Mid Valley is the specialist.** It has the highest shares of Health &
   Beauty (15.7%), Services (8.9%), Home & Living (7.2%) and Entertainment
   (8.3%), but the lowest Food & Beverage share (21.4%). IOI (30.9%) and Sunway
   (28.2%) are more food-led.

## Figures

### Overall portfolio scale

![Total shop count per mall](report/figures/figure_1_portfolio_scale.png)

### Comparative category mix

![Category mix by mall](report/figures/figure_2_category_mix.png)

### Category saturation across all malls

![Aggregated category saturation](report/figures/figure_3_category_saturation.png)

The full write-up is in [`report/report.pdf`](report/report.pdf).
