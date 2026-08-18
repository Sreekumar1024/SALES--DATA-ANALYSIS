"""
Sales Data Analytics Project
Author: Sreekumar T
Description: Loads sales data into a SQL database, runs analytical queries,
and generates visual insights using Python (Pandas + Matplotlib).
"""

import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker

# ---------------------------------------------------------
# STEP 1: Load CSV data into SQL database
# ---------------------------------------------------------
df = pd.read_csv('sales_data.csv')
conn = sqlite3.connect('sales.db')
df.to_sql('orders', conn, if_exists='replace', index=False)
print(f"Loaded {len(df)} records into SQL database.\n")

# ---------------------------------------------------------
# STEP 2: Run SQL queries for business insights
# ---------------------------------------------------------
queries = {
    "Top 5 Products by Revenue": """
        SELECT Product, SUM(Sales) AS TotalSales
        FROM orders GROUP BY Product ORDER BY TotalSales DESC LIMIT 5;
    """,
    "Revenue & Profit by Region": """
        SELECT Region, SUM(Sales) AS TotalSales, SUM(Profit) AS TotalProfit
        FROM orders GROUP BY Region ORDER BY TotalSales DESC;
    """,
    "Monthly Revenue Trend": """
        SELECT strftime('%Y-%m', OrderDate) AS Month, SUM(Sales) AS TotalSales
        FROM orders GROUP BY Month ORDER BY Month;
    """,
    "Top 5 Customers by Spend": """
        SELECT Customer, SUM(Sales) AS TotalSpend
        FROM orders GROUP BY Customer ORDER BY TotalSpend DESC LIMIT 5;
    """,
    "Profit Margin % by Category": """
        SELECT Category, ROUND(SUM(Profit)*100.0/SUM(Sales), 2) AS ProfitMarginPct
        FROM orders GROUP BY Category ORDER BY ProfitMarginPct DESC;
    """
}

for title, query in queries.items():
    print(f"--- {title} ---")
    result = pd.read_sql(query, conn)
    print(result.to_string(index=False))
    print()

# ---------------------------------------------------------
# STEP 3: Generate visual charts
# ---------------------------------------------------------
plt.style.use('seaborn-v0_8-whitegrid')

def save_chart(fig, filename):
    fig.tight_layout()
    fig.savefig(filename, dpi=150)
    plt.close(fig)
    print(f"Saved: {filename}")

# Monthly Sales Trend
df_month = pd.read_sql(queries["Monthly Revenue Trend"], conn)
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(df_month['Month'], df_month['TotalSales'], marker='o', color='#2563eb', linewidth=2)
ax.set_title('Monthly Sales Trend (2025)', fontsize=14, fontweight='bold')
ax.set_xlabel('Month'); ax.set_ylabel('Total Sales (Rs.)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: f'{x/1e6:.1f}M'))
plt.xticks(rotation=45)
save_chart(fig, 'chart1_monthly_trend.png')

# Top 5 Products
df_prod = pd.read_sql(queries["Top 5 Products by Revenue"], conn)
fig, ax = plt.subplots(figsize=(9, 5))
ax.barh(df_prod['Product'][::-1], df_prod['TotalSales'][::-1], color='#16a34a')
ax.set_title('Top 5 Products by Revenue', fontsize=14, fontweight='bold')
ax.set_xlabel('Total Sales (Rs.)')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: f'{x/1e6:.1f}M'))
save_chart(fig, 'chart2_top_products.png')

# Revenue by Region
df_region = pd.read_sql(queries["Revenue & Profit by Region"], conn)
fig, ax = plt.subplots(figsize=(8, 5))
colors = ['#2563eb', '#16a34a', '#f59e0b', '#dc2626', '#7c3aed']
ax.bar(df_region['Region'], df_region['TotalSales'], color=colors)
ax.set_title('Revenue by Region', fontsize=14, fontweight='bold')
ax.set_ylabel('Total Sales (Rs.)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: f'{x/1e6:.1f}M'))
save_chart(fig, 'chart3_region_sales.png')

# Profit Margin by Category
df_cat = pd.read_sql(queries["Profit Margin % by Category"], conn)
fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(df_cat['Category'], df_cat['Margin'] if 'Margin' in df_cat else df_cat['ProfitMarginPct'], color='#0891b2')
ax.set_title('Profit Margin % by Category', fontsize=14, fontweight='bold')
ax.set_ylabel('Profit Margin (%)')
plt.xticks(rotation=20)
save_chart(fig, 'chart4_profit_margin.png')

conn.close()
print("\nAnalysis complete. All charts saved in project folder.")
