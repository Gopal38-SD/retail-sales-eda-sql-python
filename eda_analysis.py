"""Retail Sales Exploratory Data Analysis using SQLite, Pandas, and Matplotlib."""

import sqlite3
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

DATA_PATH = Path("data/retail_sales_sample.csv")


def load_data(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["order_date"])
    df["revenue"] = (df["quantity"] * df["unit_price"] * (1 - df["discount"])).round(2)
    df["year_month"] = df["order_date"].dt.to_period("M").astype(str)
    return df


def run_sql_summary(df: pd.DataFrame) -> None:
    conn = sqlite3.connect(":memory:")
    df.to_sql("retail_sales", conn, index=False, if_exists="replace")

    kpi_query = """
    SELECT
        COUNT(DISTINCT order_id) AS total_orders,
        ROUND(SUM(revenue), 2) AS total_revenue,
        ROUND(SUM(profit), 2) AS total_profit,
        ROUND(AVG(revenue), 2) AS avg_order_value
    FROM retail_sales;
    """
    print("=== Overall KPIs ===")
    print(pd.read_sql_query(kpi_query, conn).to_string(index=False))

    category_query = """
    SELECT
        category,
        SUM(quantity) AS units_sold,
        ROUND(SUM(revenue), 2) AS revenue,
        ROUND(SUM(profit), 2) AS profit
    FROM retail_sales
    GROUP BY category
    ORDER BY revenue DESC;
    """
    print("\n=== Category Performance ===")
    print(pd.read_sql_query(category_query, conn).to_string(index=False))
    conn.close()


def plot_trends(df: pd.DataFrame) -> None:
    monthly = df.groupby("year_month")["revenue"].sum()
    fig, ax = plt.subplots(figsize=(8, 4))
    monthly.plot(kind="line", marker="o", ax=ax, title="Monthly Retail Revenue")
    ax.set_xlabel("Month")
    ax.set_ylabel("Revenue ($)")
    ax.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig("monthly_revenue.png", dpi=150)
    plt.close(fig)
    print("\nSaved chart: monthly_revenue.png")


if __name__ == "__main__":
    sales_df = load_data(DATA_PATH)
    print(f"Loaded {len(sales_df)} rows, {sales_df.isna().sum().sum()} missing values.\n")
    run_sql_summary(sales_df)
    plot_trends(sales_df)