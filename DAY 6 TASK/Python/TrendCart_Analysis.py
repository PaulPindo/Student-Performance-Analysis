
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "Excel" / "TrendCart_Cleaned.xlsx"
OUTPUT_DIR = BASE_DIR / "Visualizations"
REPORT_DIR = BASE_DIR / "Reports"

OUTPUT_DIR.mkdir(exist_ok=True)
REPORT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")

df = pd.read_excel(DATA_FILE)

print("\nTREND CART RETAIL ANALYSIS")
print("=" * 50)

print("\nDataset Shape:", df.shape)
print("\nFirst 5 Records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

numeric_columns = [
    "Age", "Quantity", "Unit_Price_INR",
    "Discount_Percent", "Discount_Amount_INR",
    "Gross_Sales_INR", "Total_Sales_INR",
    "Unit_Cost_INR", "Total_Cost_INR", "Profit_INR"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.drop_duplicates()

total_sales = df["Total_Sales_INR"].sum()
total_profit = df["Profit_INR"].sum()
total_orders = df["Order_ID"].nunique()
total_customers = df["Customer_ID"].nunique()
total_products = df["Product_ID"].nunique()
total_units = df["Quantity"].sum()

average_order_value = total_sales / total_orders if total_orders else 0
profit_margin = total_profit / total_sales * 100 if total_sales else 0
average_discount = df["Discount_Percent"].mean()

print("\nKEY PERFORMANCE INDICATORS")
print("=" * 50)
print(f"Total Sales: Rs. {total_sales:,.2f}")
print(f"Total Profit: Rs. {total_profit:,.2f}")
print(f"Total Orders: {total_orders}")
print(f"Total Customers: {total_customers}")
print(f"Total Products: {total_products}")
print(f"Units Sold: {total_units}")
print(f"Average Order Value: Rs. {average_order_value:,.2f}")
print(f"Profit Margin: {profit_margin:.2f}%")
print(f"Average Discount: {average_discount:.2f}%")

category_sales = df.groupby("Category")["Total_Sales_INR"].sum().sort_values(ascending=False)

print("\nCATEGORY-WISE SALES")
print(category_sales)

plt.figure(figsize=(10, 6))
category_sales.plot(kind="bar")
plt.title("Category-wise Sales Analysis")
plt.xlabel("Category")
plt.ylabel("Sales (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "Category_Sales.png", dpi=300)
plt.show()

category_profit = df.groupby("Category")["Profit_INR"].sum().sort_values(ascending=False)

print("\nCATEGORY-WISE PROFIT")
print(category_profit)

plt.figure(figsize=(10, 6))
category_profit.plot(kind="bar")
plt.title("Category-wise Profit Analysis")
plt.xlabel("Category")
plt.ylabel("Profit (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "Category_Profit.png", dpi=300)
plt.show()

df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Total_Sales_INR"].sum()

print("\nMONTHLY SALES")
print(monthly_sales)

plt.figure(figsize=(12, 6))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "Monthly_Sales.png", dpi=300)
plt.show()

channel_sales = df.groupby("Sales_Channel")["Total_Sales_INR"].sum()

print("\nSALES CHANNEL ANALYSIS")
print(channel_sales)

plt.figure(figsize=(7, 7))
plt.pie(channel_sales, labels=channel_sales.index, autopct="%1.1f%%")
plt.title("Sales Channel Distribution")
plt.savefig(OUTPUT_DIR / "Sales_Channel.png", dpi=300)
plt.show()

city_sales = df.groupby("City")["Total_Sales_INR"].sum().sort_values(ascending=False)

print("\nCITY-WISE SALES")
print(city_sales)

plt.figure(figsize=(12, 6))
city_sales.plot(kind="bar")
plt.title("City-wise Sales Analysis")
plt.xlabel("City")
plt.ylabel("Sales (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "City_Sales.png", dpi=300)
plt.show()

product_sales = df.groupby("Product_Name")["Total_Sales_INR"].sum().sort_values(ascending=False)

print("\nTOP 10 PRODUCTS")
print(product_sales.head(10))

plt.figure(figsize=(12, 6))
product_sales.head(10).plot(kind="bar")
plt.title("Top 10 Best Selling Products")
plt.xlabel("Product")
plt.ylabel("Sales (INR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "Top_Products.png", dpi=300)
plt.show()

payment_sales = df.groupby("Payment_Mode")["Total_Sales_INR"].sum()

print("\nPAYMENT MODE ANALYSIS")
print(payment_sales)

plt.figure(figsize=(8, 8))
plt.pie(payment_sales, labels=payment_sales.index, autopct="%1.1f%%")
plt.title("Payment Mode Distribution")
plt.savefig(OUTPUT_DIR / "Payment_Mode.png", dpi=300)
plt.show()

gender_sales = df.groupby("Gender")["Total_Sales_INR"].sum()

print("\nGENDER-WISE SALES")
print(gender_sales)

segment_sales = df.groupby("Customer_Segment")["Total_Sales_INR"].sum()

print("\nCUSTOMER SEGMENT ANALYSIS")
print(segment_sales)

correlation = df[numeric_columns].corr()

plt.figure(figsize=(12, 8))
sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "Correlation_Heatmap.png", dpi=300)
plt.show()

summary = pd.DataFrame({
    "Metric": [
        "Total Sales",
        "Total Profit",
        "Total Orders",
        "Total Customers",
        "Total Products",
        "Units Sold",
        "Average Order Value",
        "Profit Margin",
        "Average Discount"
    ],
    "Value": [
        total_sales,
        total_profit,
        total_orders,
        total_customers,
        total_products,
        total_units,
        average_order_value,
        profit_margin,
        average_discount
    ]
})

summary.to_excel(REPORT_DIR / "TrendCart_KPI_Summary.xlsx", index=False)

category_sales.to_excel(REPORT_DIR / "Category_Sales.xlsx")
monthly_sales.to_excel(REPORT_DIR / "Monthly_Sales.xlsx")
city_sales.to_excel(REPORT_DIR / "City_Sales.xlsx")

df.to_excel(REPORT_DIR / "TrendCart_Processed_Data.xlsx", index=False)

print("\n" + "=" * 50)
print("TREND CART ANALYSIS COMPLETED SUCCESSFULLY")
print("Charts saved in Visualizations folder")
print("Reports saved in Reports folder")
print("=" * 50)

print("\nTREND CART BUSINESS INSIGHTS")
print("=" * 50)

best_category = category_sales.idxmax()
best_category_sales = category_sales.max()

lowest_category = category_sales.idxmin()
lowest_category_sales = category_sales.min()

best_city = city_sales.idxmax()
best_city_sales = city_sales.max()

best_product = product_sales.idxmax()
best_product_sales = product_sales.max()

best_channel = channel_sales.idxmax()
best_channel_sales = channel_sales.max()

best_payment = payment_sales.idxmax()
best_payment_sales = payment_sales.max()

best_month = monthly_sales.idxmax()
best_month_sales = monthly_sales.max()

print(f"\nBest Performing Category: {best_category}")
print(f"Category Sales: Rs. {best_category_sales:,.2f}")

print(f"\nLowest Performing Category: {lowest_category}")
print(f"Category Sales: Rs. {lowest_category_sales:,.2f}")

print(f"\nTop Sales City: {best_city}")
print(f"City Sales: Rs. {best_city_sales:,.2f}")

print(f"\nBest Selling Product: {best_product}")
print(f"Product Sales: Rs. {best_product_sales:,.2f}")

print(f"\nBest Sales Channel: {best_channel}")
print(f"Channel Sales: Rs. {best_channel_sales:,.2f}")

print(f"\nMost Used Payment Mode: {best_payment}")
print(f"Payment Sales: Rs. {best_payment_sales:,.2f}")

print(f"\nHighest Sales Month: {best_month}")
print(f"Monthly Sales: Rs. {best_month_sales:,.2f}")

insights = pd.DataFrame({
    "Analysis": [
        "Best Performing Category",
        "Lowest Performing Category",
        "Top Sales City",
        "Best Selling Product",
        "Best Sales Channel",
        "Most Used Payment Mode",
        "Highest Sales Month"
    ],
    "Finding": [
        best_category,
        lowest_category,
        best_city,
        best_product,
        best_channel,
        best_payment,
        best_month
    ],
    "Sales Value": [
        best_category_sales,
        lowest_category_sales,
        best_city_sales,
        best_product_sales,
        best_channel_sales,
        best_payment_sales,
        best_month_sales
    ]
})

insights.to_excel(REPORT_DIR / "TrendCart_Business_Insights.xlsx", index=False)

print("\nBusiness Insights Exported Successfully!")
