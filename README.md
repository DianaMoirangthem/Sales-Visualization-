# Sales Performance Analysis - Data Visualization Project


Online Dashboard link : (https://wnf5b5jjkthyvjaasnxghf.streamlit.app/)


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

<img width="3300" height="1500" alt="02_monthly_revenue" src="https://github.com/user-attachments/assets/b4f8f3e5-609c-40bd-bb36-5c01825860fd" />

<img width="2400" height="1500" alt="03_revenue_by_region" src="https://github.com/user-attachments/assets/1cbfd490-65de-4b92-a7b9-21620cca9c3f" />

<img width="2700" height="1500" alt="04_profit_by_category" src="https://github.com/user-attachments/assets/c912fa68-96cf-494b-b63a-eaf4317da180" />

<img width="2400" height="1500" alt="05_discount_vs_revenue" src="https://github.com/user-attachments/assets/6b316902-1e04-4ef2-b759-e5cbf1d85f36" />

<img width="2700" height="1800" alt="06_correlation_heatmap" src="https://github.com/user-attachments/assets/37858ce9-d48e-4d66-a7ba-f788378c484f" />


## Suggested interpretation
Compare product and regional revenue, inspect monthly trends, compare profit by category,
and use the scatter plot and correlation heatmap to explore relationships. Do not assume
correlation proves causation.

## Important
This is synthetic sample data created for educational practice. Do not present it as
real business data.
