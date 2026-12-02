# Mall Tenant Mix Analysis

A comparison of the retail tenant mix at IOI City Mall, Sunway Pyramid and
Mid Valley Megamall.

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Requests](https://img.shields.io/badge/Requests-HTTP-2C5BB4?style=flat-square)](https://requests.readthedocs.io/)
[![Beautiful Soup](https://img.shields.io/badge/Beautiful%20Soup%204-HTML%20parsing-43B02A?style=flat-square)](https://www.crummy.com/software/BeautifulSoup/)
[![pandas](https://img.shields.io/badge/pandas-data%20analysis-150458?style=flat-square&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-visualisation-11557C?style=flat-square&logo=matplotlib&logoColor=white)](https://matplotlib.org/)
[![Seaborn](https://img.shields.io/badge/Seaborn-statistical%20charts-4C72B0?style=flat-square)](https://seaborn.pydata.org/)

## Research question

How does the retail tenant mix of the three malls compare, and which categories
dominate each mall?

## At a glance

| Mall | Stores | Share |
| --- | ---: | ---: |
| Sunway Pyramid | 787 | 38.4% |
| IOI City Mall | 713 | 34.8% |
| Mid Valley Megamall | 550 | 26.8% |
| **Total** | **2,050** | **100.0%** |

Fashion and Food & Beverage account for 55.5% of all category assignments.

## Data

The dataset is a snapshot of the public tenant directories. The three scrapers
in `src/` produce 2,132 raw rows in `data/raw/shops.csv`. Cleaning removes
duplicate mall-shop records and location-only categories, giving 2,050 stores
in `data/clean/shops_cleaned.csv`.

Because the source directories can change, rerunning the scrapers may produce
a different snapshot.

## Method

1. **Collect** the tenant lists:
   - `scrape_ioi_city_mall.py` parses the IOI City Mall HTML directory.
   - `scrape_sunway_pyramid.py` pages through the Sunway Pyramid public JSON API.
   - `scrape_mid_valley.py` parses the Mid Valley Megamall HTML directory.
2. **Clean** the data in `src/analysis.py`:
   - normalise shop names and merge categories for the same shop across malls;
   - fill 12 missing Sunway Pyramid categories from the shop type;
   - map naming variants to nine standard categories with
     `category_mapping.json`;
   - remove location-only labels and duplicate mall-shop records.
3. **Analyse** store counts and category shares. A multi-category store is
   counted once in each category. The script also generates the figures in
   `report/figures/`.

## Key findings

1. **Sunway Pyramid has the largest portfolio.** Its 787 stores represent
   38.4% of the sample, ahead of IOI City Mall (713) and Mid Valley Megamall
   (550).
2. **Fashion and Food & Beverage anchor every mall.** The two categories
   account for 647 and 618 assignments, or 55.5% of the 2,279 total. Their
   combined share is 60.0% at IOI, 57.2% at Sunway and 48.2% at Mid Valley.
3. **Mid Valley is the specialist.** It has the highest shares of Health &
   Beauty (15.7%), Services (8.9%), Home & Living (7.2%) and Entertainment
   (8.3%), but the lowest Food & Beverage share (21.4%). IOI (30.9%) and
   Sunway (28.2%) are more food-led.

### Category totals

| Category | Assignments | Share |
| --- | ---: | ---: |
| Fashion | 647 | 28.4% |
| Food & Beverage | 618 | 27.1% |
| Health & Beauty | 300 | 13.2% |
| Digital Lifestyle | 166 | 7.3% |
| Entertainment | 149 | 6.5% |
| Services | 132 | 5.8% |
| Home & Living | 122 | 5.4% |
| Children & Maternity | 116 | 5.1% |
| Anchor | 29 | 1.3% |
| **Total** | **2,279** | **100.0%** |

## Figures

### Overall portfolio scale

![Total shop count per mall](report/figures/figure_1_portfolio_scale.png)

### Comparative category mix

![Category mix by mall](report/figures/figure_2_category_mix.png)

### Category saturation across all malls

![Aggregated category saturation](report/figures/figure_3_category_saturation.png)

The full write-up is in [`report/report.pdf`](report/report.pdf).

## Reproduce

Run from the repository root:

```bash
python -m pip install -r requirements.txt
python src/scrape_ioi_city_mall.py
python src/scrape_sunway_pyramid.py
python src/scrape_mid_valley.py
python src/analysis.py
```

`src/analysis.py` overwrites `data/clean/shops_cleaned.csv` and the three
figure files on each run.

## Repository structure

```text
.
├── data/
│   ├── raw/shops.csv
│   └── clean/shops_cleaned.csv
├── report/
│   ├── figures/
│   └── report.pdf
├── src/
│   ├── scrape_ioi_city_mall.py
│   ├── scrape_sunway_pyramid.py
│   ├── scrape_mid_valley.py
│   └── analysis.py
├── category_mapping.json
├── requirements.txt
└── README.md
```

## Notes and limitations

- Directory categories are self-reported by each mall, so classification is
  not perfectly consistent.
- Shops with the same normalised name are treated as one brand across malls.
- Multi-category stores contribute once to each category, so category
  assignments exceed the store count.

## License

The code is released under the [MIT License](LICENSE). The underlying tenant
directory data remains subject to the terms of the respective mall websites.
