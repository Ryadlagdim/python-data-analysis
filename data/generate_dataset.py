"""Generate a reproducible synthetic retail sales dataset (CSV)."""

import csv
import random
from datetime import date, timedelta

REGIONS = ["North", "South", "East", "West"]
CATEGORIES = ["Electronics", "Clothing", "Grocery", "Furniture", "Sports"]
PRODUCTS = {
    "Electronics": ["Laptop", "Headphones", "Smartphone", "Tablet"],
    "Clothing": ["T-Shirt", "Jeans", "Jacket", "Sneakers"],
    "Grocery": ["Coffee", "Rice", "Olive Oil", "Chocolate"],
    "Furniture": ["Desk", "Chair", "Bookshelf", "Lamp"],
    "Sports": ["Yoga Mat", "Dumbbells", "Football", "Racket"],
}
PRICE_RANGE = {
    "Electronics": (80, 1200),
    "Clothing": (15, 120),
    "Grocery": (3, 25),
    "Furniture": (40, 500),
    "Sports": (10, 150),
}


def generate(rows=2000, seed=42, path="data/sales.csv"):
    rng = random.Random(seed)
    start = date(2025, 1, 1)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh)
        writer.writerow(
            ["order_id", "date", "region", "category", "product", "units", "unit_price"]
        )
        for i in range(1, rows + 1):
            day = start + timedelta(days=rng.randint(0, 364))
            region = rng.choice(REGIONS)
            category = rng.choice(CATEGORIES)
            product = rng.choice(PRODUCTS[category])
            lo, hi = PRICE_RANGE[category]
            unit_price = round(rng.uniform(lo, hi), 2)
            units = rng.randint(1, 8)
            writer.writerow(
                [f"ORD-{i:05d}", day.isoformat(), region, category, product, units, unit_price]
            )
    print(f"wrote {rows} rows to {path}")


if __name__ == "__main__":
    generate()
