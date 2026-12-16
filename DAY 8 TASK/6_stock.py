import pandas as pd
import numpy as np

data = {
    "Product_ID": [501, 502, 503, 504, 505, 506, 507, 508, 509, 510],
    "Product": ["Laptop", "Mobile", "Keyboard", "Mouse", "Monitor",
                "Tablet", "Headphone", "Printer", "Speaker", "Webcam"],
    "Category": ["Electronics", "Electronics", "Accessories", "Accessories",
                 "Electronics", "Electronics", "Accessories", "Electronics",
                 "Accessories", "Accessories"],
    "Stock": [10, 25, 50, 5, 15, 8, 40, 12, 3, 30],
    "Price": [50000, 15000, 1000, 500, 12000,
              20000, 2000, 10000, 3000, 1500],
    "Sold": [5, 20, 30, 2, 10, 6, 25, 8, 1, 15]
}

df = pd.DataFrame(data)

print("\n===== INVENTORY DATASET =====")
print(df)

df["Remaining_Stock"] = df["Stock"] - df["Sold"]
df["Stock_Value"] = df["Stock"] * df["Price"]
df["Remaining_Value"] = df["Remaining_Stock"] * df["Price"]

print("\n===== DATASET INFORMATION =====")
print("Total Products:", len(df))
print("Rows and Columns:", df.shape)
print("Column Names:", df.columns.tolist())

print("\n===== INVENTORY ANALYSIS =====")
print("Total Stock:", df["Stock"].sum())
print("Total Sold:", df["Sold"].sum())
print("Remaining Stock:", df["Remaining_Stock"].sum())
print("Total Stock Value:", df["Stock_Value"].sum())
print("Remaining Stock Value:", df["Remaining_Value"].sum())

print("\n===== CATEGORY-WISE STOCK =====")
print(df.groupby("Category")["Stock"].sum())

print("\n===== CATEGORY-WISE SALES =====")
print(df.groupby("Category")["Sold"].sum())

print("\n===== TOP 3 SELLING PRODUCTS =====")
print(df.nlargest(3, "Sold")[["Product", "Sold"]])

print("\n===== LOW STOCK PRODUCTS =====")
print(df[df["Remaining_Stock"] < 5][["Product", "Remaining_Stock"]])

print("\n===== HIGH STOCK PRODUCTS =====")
print(df[df["Remaining_Stock"] >= 20][["Product", "Remaining_Stock"]])

df["Stock_Status"] = np.where(
    df["Remaining_Stock"] < 5, "Low Stock", "Available"
)

print("\n===== STOCK STATUS =====")
print(df[["Product", "Remaining_Stock", "Stock_Status"]])

df["Sales_Status"] = np.where(
    df["Sold"] >= 15, "Fast Moving", "Slow Moving"
)

print("\n===== PRODUCT MOVEMENT =====")
print(df[["Product", "Sold", "Sales_Status"]])

print("\n===== UNIQUE PRODUCT CATEGORIES =====")
print(df["Category"].unique())

print("\n===== SORTED INVENTORY REPORT =====")
print(df.sort_values("Sold", ascending=False))

print("\n===== FINAL INVENTORY SUMMARY =====")
print("Total Products:", len(df))
print("Total Units Sold:", df["Sold"].sum())
print("Total Remaining Stock:", df["Remaining_Stock"].sum())
print("Best Selling Product:", df.loc[df["Sold"].idxmax(), "Product"])
print("Lowest Stock Product:",
      df.loc[df["Remaining_Stock"].idxmin(), "Product"])

df.to_excel("(6)Inventory_Stock_Report.xlsx", index=False)

print("\nExcel Report Generated Successfully!")