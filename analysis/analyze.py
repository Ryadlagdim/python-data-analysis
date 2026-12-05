"""Analyze the sales dataset and produce a report plus charts."""

import os

import matplotlib

matplotlib.use("Agg")  # render without a display
import matplotlib.pyplot as plt
import pandas as pd

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "sales.csv")
OUT_DIR = os.path.join(os.path.dirname(__file__), "..", "output")


def load(path=DATA_PATH):
    df = pd.read_csv(path, parse_dates=["date"])
    df["revenue"] = df["units"] * df["unit_price"]
    df["month"] = df["date"].dt.to_period("M").astype(str)
    return df


def summarize(df):
    lines = []
    lines.append(f"Orders:          {len(df)}")
    lines.append(f"Total revenue:   {df['revenue'].sum():,.2f}")
    lines.append(f"Average order:   {df['revenue'].mean():,.2f}")
    lines.append(f"Units sold:      {df['units'].sum()}")
    lines.append("")
    lines.append("Revenue by category:")
    for cat, rev in df.groupby("category")["revenue"].sum().sort_values(ascending=False).items():
        lines.append(f"  {cat:<13} {rev:>14,.2f}")
    lines.append("")
    lines.append("Revenue by region:")
    for reg, rev in df.groupby("region")["revenue"].sum().sort_values(ascending=False).items():
        lines.append(f"  {reg:<13} {rev:>14,.2f}")
    top = df.groupby("product")["revenue"].sum().idxmax()
    lines.append("")
    lines.append(f"Best product by revenue: {top}")
    return "\n".join(lines)


def make_charts(df, out_dir=OUT_DIR):
    os.makedirs(out_dir, exist_ok=True)

    monthly = df.groupby("month")["revenue"].sum()
    fig, ax = plt.subplots(figsize=(10, 4))
    monthly.plot(ax=ax, marker="o")
    ax.set_title("Monthly revenue")
    ax.set_ylabel("Revenue")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "monthly_revenue.png"), dpi=120)
    plt.close(fig)

    by_cat = df.groupby("category")["revenue"].sum().sort_values()
    fig, ax = plt.subplots(figsize=(8, 4))
    by_cat.plot.barh(ax=ax, color="#3b82f6")
    ax.set_title("Revenue by category")
    ax.set_xlabel("Revenue")
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "revenue_by_category.png"), dpi=120)
    plt.close(fig)

    pivot = df.pivot_table(index="region", columns="category", values="revenue", aggfunc="sum")
    fig, ax = plt.subplots(figsize=(8, 4))
    im = ax.imshow(pivot.values, cmap="YlGnBu", aspect="auto")
    ax.set_xticks(range(len(pivot.columns)), pivot.columns, rotation=30, ha="right")
    ax.set_yticks(range(len(pivot.index)), pivot.index)
    ax.set_title("Revenue heatmap: region x category")
    fig.colorbar(im, ax=ax)
    fig.tight_layout()
    fig.savefig(os.path.join(out_dir, "heatmap_region_category.png"), dpi=120)
    plt.close(fig)


def main():
    df = load()
    report = summarize(df)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "report.txt"), "w", encoding="utf-8") as fh:
        fh.write(report + "\n")
    make_charts(df)
    print(report)
    print(f"\nCharts and report written to {OUT_DIR}/")


if __name__ == "__main__":
    main()
