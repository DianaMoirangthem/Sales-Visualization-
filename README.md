# Sales Performance Analysis - Data Visualization Project


Local Dashboard link : http://localhost:8502


## Project overview
Analyze a simulated retail sales dataset with Python, Pandas, Matplotlib, and Seaborn.

## Files
- `sales_data.csv`: 120 simulated transaction records.
- `sales_analysis.py`: complete analysis and chart-generation script.
- `requirements.txt`: required Python packages.
- `charts/`: created automatically when the script runs.

## Dataset columns
Order_ID, Order_Date, Product, Category, Region, Customer_Segment,
Sales_Channel, Quantity, Unit_Price_INR, Discount_Pct, Revenue_INR,
Cost_INR, Profit_INR, Payment_Method.

`Discount_Pct` is stored as a fraction: 0.10 means 10%.
Revenue = Quantity × Unit Price × (1 − Discount).
Profit = Revenue − Cost.

## Step-by-step instructions
1. Install Python 3.10+.
2. Put `sales_data.csv`, `sales_analysis.py`, and `requirements.txt` in the same folder.
3. Open a terminal in that folder.
4. Install packages: `pip install -r requirements.txt`
5. Run: `python sales_analysis.py`
6. View the charts in the `charts` folder and review the KPI output in the terminal.






<img width="3000" height="1800" alt="01_revenue_by_product" src="https://github.com/user-attachments/assets/754ac78f-6c41-41c2-90ee-1b90fdccb6ba" />








## Suggested interpretation
Compare product and regional revenue, inspect monthly trends, compare profit by category,
and use the scatter plot and correlation heatmap to explore relationships. Do not assume
correlation proves causation.

## Important
This is synthetic sample data created for educational practice. Do not present it as
real business data.
