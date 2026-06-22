# Power BI Dashboard Guide

Use this guide to create screenshots for your GitHub project.

## Dataset

Import:

```text
output/cleaned_sales_quotes.csv
```

## Suggested Dashboard Page

Create one dashboard page titled:

```text
AWS Sales Analytics Dashboard
```

## Visuals to Add

### KPI Cards

Create cards for:

- Total Quoted Revenue
- Won Revenue
- Open Pipeline
- Average Quote Size
- Win Rate Percent

You can use `sales_kpi_summary.csv` or create DAX measures from `cleaned_sales_quotes.csv`.

### Bar Chart: Revenue by Region

Axis:
- region

Values:
- quote_amount or won_revenue

### Bar Chart: Quotes by Product Category

Axis:
- product_category

Values:
- quote_id count

### Line Chart: Monthly Quote Trend

Axis:
- quote_month

Values:
- quote_amount

### Table: Top Quotes

Columns:
- quote_id
- quote_date
- region
- industry
- product_category
- quote_amount
- status

## Screenshot Instructions

After creating the dashboard:

1. Save the Power BI file.
2. Take a screenshot of the dashboard.
3. Add it to the `screenshots/` folder.
4. Update the README with:

```markdown
## Dashboard Screenshot

![Dashboard Screenshot](screenshots/dashboard.png)
```
