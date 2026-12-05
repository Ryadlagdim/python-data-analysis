# Retail Sales Data Analysis

A complete data analysis project in Python: generate (or load) a retail sales dataset, compute the key business metrics and produce charts.

![Monthly revenue](output/monthly_revenue.png)

## Screenshots

![Console report](screenshots/report.png)

_Captured from a real run._

## What it does

1. `data/generate_dataset.py` creates a reproducible 2,000-order sales dataset (`data/sales.csv`) with regions, categories, products, units and prices. Seeded, so you get the same data every run.
2. `analysis/analyze.py` loads the CSV with pandas, computes revenue per order, then reports:
   - total / average revenue, units sold
   - revenue by category and by region
   - best-selling product
   - three charts saved to `output/`

## Example output

```
Orders:          2000
Total revenue:   1,904,815.09
Average order:   952.41
Best product by revenue: Smartphone
```

| Revenue by category | Heatmap |
| --- | --- |
| ![Category](output/revenue_by_category.png) | ![Heatmap](output/heatmap_region_category.png) |

## Requirements

```bash
pip install pandas matplotlib
```

## Run

```bash
python data/generate_dataset.py   # create data/sales.csv (first time only)
python analysis/analyze.py        # prints the report, writes output/
```

## Structure

```
data/generate_dataset.py   # synthetic dataset generator (seeded)
data/sales.csv             # the dataset itself
analysis/analyze.py        # the analysis pipeline
output/                    # report.txt + PNG charts (committed)
```
