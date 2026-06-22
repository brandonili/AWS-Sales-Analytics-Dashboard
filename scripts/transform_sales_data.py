"""
Transform raw sales quote data into reporting-ready datasets.

Run:
    python scripts/transform_sales_data.py
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_FILE = BASE_DIR / "data" / "sales_quotes_raw.csv"
OUTPUT_DIR = BASE_DIR / "output"

def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    df = pd.read_csv(RAW_FILE)

    # Basic cleaning
    df["quote_date"] = pd.to_datetime(df["quote_date"])
    df["quote_amount"] = pd.to_numeric(df["quote_amount"], errors="coerce").fillna(0)
    df["estimated_margin_percent"] = pd.to_numeric(
        df["estimated_margin_percent"], errors="coerce"
    ).fillna(0)

    # Add useful reporting columns
    df["quote_month"] = df["quote_date"].dt.to_period("M").astype(str)
    df["is_won"] = df["status"].eq("Won")
    df["is_open"] = df["status"].eq("Open")
    df["won_revenue"] = df.apply(
        lambda row: row["quote_amount"] if row["status"] == "Won" else 0, axis=1
    )
    df["open_pipeline"] = df.apply(
        lambda row: row["quote_amount"] if row["status"] == "Open" else 0, axis=1
    )

    # KPI summary
    total_quotes = len(df)
    won_quotes = int(df["is_won"].sum())
    win_rate = round((won_quotes / total_quotes) * 100, 2) if total_quotes else 0

    kpis = pd.DataFrame([
        {"metric": "Total Quotes", "value": total_quotes},
        {"metric": "Total Quoted Revenue", "value": round(df["quote_amount"].sum(), 2)},
        {"metric": "Won Revenue", "value": round(df["won_revenue"].sum(), 2)},
        {"metric": "Open Pipeline", "value": round(df["open_pipeline"].sum(), 2)},
        {"metric": "Average Quote Size", "value": round(df["quote_amount"].mean(), 2)},
        {"metric": "Win Rate Percent", "value": win_rate},
    ])

    df.to_csv(OUTPUT_DIR / "cleaned_sales_quotes.csv", index=False)
    kpis.to_csv(OUTPUT_DIR / "sales_kpi_summary.csv", index=False)

    print("Created output/cleaned_sales_quotes.csv")
    print("Created output/sales_kpi_summary.csv")
    print(kpis)

if __name__ == "__main__":
    main()
