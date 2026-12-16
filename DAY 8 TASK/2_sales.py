import pandas as pd
import numpy as np

data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop", "Mobile",
                "Headphone", "Tablet", "Laptop", "Headphone", "Mobile"],
    "Category": ["Electronics", "Electronics", "Electronics", "Electronics",
                 "Electronics", "Accessories", "Electronics", "Electronics",
                 "Accessories", "Electronics"],
    "Quantity": [2, 5, 3, 1, 4, 6, 2, 3, 5, 2],
    "Price": [50000, 15000, 20000, 50000, 15000,
              2000, 20000, 50000, 2000, 15000],
    "Region": ["Chennai", "Madurai", "Trichy", "Chennai", "Coimbatore",
               "Madurai", "Trichy", "Coimbatore", "Chennai", "Madurai"]
}

df = pd.DataFrame(data)

print("\n===== SALES DATASET =====")
print(df)

df["Revenue"] = df["Quantity"] * df["Price"]

print("\n===== DATASET INFORMATION =====")
print("Total Orders:", len(df))
print("Rows and Columns:", df.shape)
print("Column Names:", df.columns.tolist())

print("\n===== SALES ANALYSIS =====")
print("Total Revenue:", df["Revenue"].sum())
print("Average Revenue:", df["Revenue"].mean())
print("Highest Revenue:", df["Revenue"].max())
print("Lowest Revenue:", df["Revenue"].min())
print("Total Quantity Sold:", df["Quantity"].sum())

print("\n===== CATEGORY-WISE REVENUE =====")
print(df.groupby("Category")["Revenue"].sum())

print("\n===== REGION-WISE REVENUE =====")
print(df.groupby("Region")["Revenue"].sum())

print("\n===== TOP 3 PRODUCTS BY REVENUE =====")
print(df.nlargest(3, "Revenue")[["Product", "Revenue"]])

print("\n===== HIGH VALUE ORDERS =====")
print(df[df["Revenue"] > 50000])

print("\n===== LOW VALUE ORDERS =====")
print(df[df["Revenue"] < 20000])

df["Sales_Status"] = np.where(
    df["Revenue"] >= 50000, "High Sales", "Low Sales"
)

print("\n===== SALES STATUS =====")
print(df[["Product", "Revenue", "Sales_Status"]])

print("\n===== SORTED SALES REPORT =====")
print(df.sort_values("Revenue", ascending=False))

print("\n===== FINAL SALES SUMMARY =====")
print("Total Orders:", len(df))
print("Total Revenue:", df["Revenue"].sum())
print("Average Revenue:", round(df["Revenue"].mean(), 2))
print("Best Selling Product:",
      df.groupby("Product")["Quantity"].sum().idxmax())
print("Highest Revenue Order:", df.loc[df["Revenue"].idxmax(), "Order_ID"])

df.to_excel("(2)Sales_Revenue_Report.xlsx", index=False)

print("\nExcel Report Generated Successfully!")