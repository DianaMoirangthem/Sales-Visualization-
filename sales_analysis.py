# SALES PERFORMANCE ANALYSIS - DATA VISUALIZATION PROJECT
# Dataset: sales_data.csv (simulated learning data)
# Run: python sales_analysis.py

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the dataset
DATA_FILE = Path(__file__).with_name("sales_data.csv")
df = pd.read_csv(DATA_FILE)

# 2. Inspect the data
print("\nFIRST FIVE ROWS")
print(df.head())
print("\nDATASET SHAPE:", df.shape)
print("\nDATA TYPES AND NON-NULL COUNTS")
df.info()
print("\nSUMMARY STATISTICS")
print(df.select_dtypes(include="number").describe())
print("\nMISSING VALUES")
print(df.isnull().sum())

# 3. Prepare data
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

# 4. Create output folder and chart style
output_dir = Path(__file__).with_name("charts")
output_dir.mkdir(exist_ok=True)
sns.set_theme(style="whitegrid", palette="deep")

# Chart 1: Revenue by product
product_sales = df.groupby("Product", as_index=False)["Revenue_INR"].sum()
product_sales = product_sales.sort_values("Revenue_INR", ascending=False)
plt.figure(figsize=(10, 6))
sns.barplot(data=product_sales, x="Revenue_INR", y="Product", color="steelblue")
plt.title("Total Revenue by Product")
plt.xlabel("Revenue (INR)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(output_dir / "01_revenue_by_product.png", dpi=300)
plt.show()

# Chart 2: Monthly revenue trend
monthly_sales = df.groupby("Month", as_index=False)["Revenue_INR"].sum()
plt.figure(figsize=(11, 5))
sns.lineplot(data=monthly_sales, x="Month", y="Revenue_INR", marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(output_dir / "02_monthly_revenue.png", dpi=300)
plt.show()

# Chart 3: Revenue by region
region_sales = df.groupby("Region", as_index=False)["Revenue_INR"].sum()
plt.figure(figsize=(8, 5))
sns.barplot(data=region_sales, x="Region", y="Revenue_INR", color="steelblue")
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue (INR)")
plt.tight_layout()
plt.savefig(output_dir / "03_revenue_by_region.png", dpi=300)
plt.show()

# Chart 4: Profit by category
category_profit = df.groupby("Category", as_index=False)["Profit_INR"].sum()
plt.figure(figsize=(9, 5))
sns.barplot(data=category_profit, x="Category", y="Profit_INR", color="steelblue")
plt.title("Total Profit by Product Category")
plt.xlabel("Category")
plt.ylabel("Profit (INR)")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(output_dir / "04_profit_by_category.png", dpi=300)
plt.show()

# Chart 5: Revenue and discount relationship
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Discount_Pct", y="Revenue_INR",
                hue="Category", alpha=0.8)
plt.title("Discount Percentage vs Revenue")
plt.xlabel("Discount (fraction; 0.10 = 10%)")
plt.ylabel("Revenue (INR)")
plt.tight_layout()
plt.savefig(output_dir / "05_discount_vs_revenue.png", dpi=300)
plt.show()

# Chart 6: Correlation heatmap
numeric_cols = ["Quantity", "Unit_Price_INR", "Discount_Pct",
                "Revenue_INR", "Cost_INR", "Profit_INR"]
plt.figure(figsize=(9, 6))
sns.heatmap(df[numeric_cols].corr(), annot=True, cmap="coolwarm",
            fmt=".2f", linewidths=0.5)
plt.title("Correlation Heatmap of Sales Metrics")
plt.tight_layout()
plt.savefig(output_dir / "06_correlation_heatmap.png", dpi=300)
plt.show()

# 5. Key performance indicators (KPIs)
total_revenue = df["Revenue_INR"].sum()
total_profit = df["Profit_INR"].sum()
total_orders = df["Order_ID"].nunique()
total_units = df["Quantity"].sum()
avg_order_value = total_revenue / total_orders
profit_margin = (total_profit / total_revenue) * 100 if total_revenue else 0

print("\n========== SALES KPI SUMMARY ==========")
print(f"Total revenue:       Rs. {total_revenue:,.2f}")
print(f"Total profit:        Rs. {total_profit:,.2f}")
print(f"Total orders:        {total_orders}")
print(f"Total units sold:    {total_units}")
print(f"Average order value: Rs. {avg_order_value:,.2f}")
print(f"Profit margin:       {profit_margin:.2f}%")

# 6. Generate concise insight tables
print("\nTOP 5 PRODUCTS BY REVENUE")
print(product_sales.head().to_string(index=False))
print("\nREGIONAL REVENUE")
print(region_sales.sort_values("Revenue_INR", ascending=False).to_string(index=False))
print("\nPROFIT BY CATEGORY")
print(category_profit.sort_values("Profit_INR", ascending=False).to_string(index=False))

# 7. Export summary tables
product_sales.to_csv(output_dir / "product_sales_summary.csv", index=False)
monthly_sales.to_csv(output_dir / "monthly_sales_summary.csv", index=False)
region_sales.to_csv(output_dir / "region_sales_summary.csv", index=False)
category_profit.to_csv(output_dir / "category_profit_summary.csv", index=False)

print(f"\nDone! Charts and summary CSV files saved in: {output_dir}")
