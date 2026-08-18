# Sales Data Analytics Project

**Author:** Sreekumar T
**Tech Stack:** Python, SQL (SQLite), Pandas, Matplotlib
**GitHub:** https://github.com/Sreekumar1024

## Overview
This project analyzes one year (2025) of sales data for a retail business across 5 regions and 5 product categories. It demonstrates an end-to-end data analytics workflow: loading raw data into a SQL database, writing analytical SQL queries, and using Python to generate visual business insights.

## Objective
To answer key business questions:
- Which products generate the most revenue?
- Which region performs best in sales and profit?
- How does revenue trend across the year?
- Who are the top customers by spend?
- Which product category has the highest profit margin?

## Workflow
1. **Data Preparation** — Generated/cleaned a structured sales dataset (`sales_data.csv`) with 1,000 orders across regions, categories, and customers.
2. **SQL Database** — Loaded the data into a SQLite database (`sales.db`) and wrote SQL queries to extract key business metrics (top products, regional performance, monthly trends, top customers, profit margins).
3. **Python Analysis** — Used Pandas to run and process SQL query results.
4. **Visualization** — Used Matplotlib to create clear, presentation-ready charts for each insight.

## Key Insights
- **Top product:** Bookshelf generated the highest revenue among all products.
- **Best region:** West region led in total sales, followed closely by Central.
- **Seasonality:** Sales peaked in October and dipped in December.
- **Profit margins:** Groceries had the highest profit margin (~21%), while Furniture had the lowest (~19%).

## Files in this project
| File | Description |
|---|---|
| `sales_data.csv` | Raw sales dataset (1,000 records) |
| `sales.db` | SQLite database with the `orders` table |
| `analysis.py` | Full Python script: SQL queries + chart generation |
| `chart1_monthly_trend.png` | Monthly sales trend chart |
| `chart2_top_products.png` | Top 5 products by revenue |
| `chart3_region_sales.png` | Revenue by region |
| `chart4_profit_margin.png` | Profit margin % by category |

## How to run
```bash
pip install pandas matplotlib
python analysis.py
```

## Skills Demonstrated
Python · SQL · Data Analysis · Data Visualization · Database Management (DBMS) · Business Insight Reporting
