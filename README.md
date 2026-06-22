# AWS Sales Analytics Dashboard

A beginner-friendly cloud analytics project built with **Python, SQL-style data analysis, AWS S3, and Power BI**.

This project simulates a sales and quoting analytics workflow inspired by real business reporting needs. It shows how raw sales quote data can be cleaned, transformed, uploaded to AWS S3, and used for dashboard reporting.

## Project Goal

The goal of this project is to demonstrate basic cloud data analytics skills:

- Clean and transform sales quote data with Python
- Calculate business KPIs such as total quoted revenue, win rate, open pipeline, and average deal size
- Prepare cleaned datasets for Power BI dashboarding
- Store reporting data in Amazon S3
- Document a simple end-to-end analytics workflow

## Tools Used

- Python
- Pandas
- AWS S3
- Boto3
- Power BI
- Git / GitHub

## Project Structure

```text
aws-sales-analytics-dashboard/
├── data/
│   └── sales_quotes_raw.csv
├── output/
│   ├── cleaned_sales_quotes.csv
│   └── sales_kpi_summary.csv
├── scripts/
│   ├── transform_sales_data.py
│   └── upload_to_s3.py
├── dashboards/
│   └── powerbi_dashboard_guide.md
├── screenshots/
├── README.md
└── requirements.txt
```

## Key Metrics

This project calculates:

- Total quoted revenue
- Won revenue
- Open pipeline value
- Win rate
- Average quote size
- Quote count by region
- Quote count by product category
- Monthly quoting trends

## How to Run

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the transformation script:

```bash
python scripts/transform_sales_data.py
```

3. Optional: Upload files to AWS S3:

```bash
python scripts/upload_to_s3.py
```

Before uploading, update the bucket name in `upload_to_s3.py`.

## Power BI Dashboard Ideas

Use `output/cleaned_sales_quotes.csv` in Power BI to create:

- KPI cards for total revenue, won revenue, open pipeline, and win rate
- Bar chart for sales by region
- Bar chart for sales by product category
- Line chart for monthly quote trends
- Table showing top quotes by amount

## Resume Description

**AWS Sales Analytics Dashboard | Python, SQL, AWS S3, Power BI**

- Built a cloud-based sales analytics project using Python, AWS S3, and Power BI.
- Cleaned and transformed sales quote data to create reporting-ready datasets.
- Created KPI summaries for quoted revenue, win rate, open pipeline value, and sales activity.
- Used Amazon S3 to store project datasets and demonstrate cloud-based data storage.
- Designed dashboard requirements to support business reporting and decision-making.

## Notes

This is a personal learning project using sample data. No real company or customer data is included.
