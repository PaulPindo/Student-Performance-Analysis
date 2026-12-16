import pandas as pd
import numpy as np

data = {
    "Customer_ID": [301, 302, 303, 304, 305, 306, 307, 308, 309, 310],
    "Name": ["Arun", "Priya", "Kumar", "Divya", "Manoj",
             "Ravi", "Sneha", "Vijay", "Anu", "Karthik"],
    "Age": [22, 25, 30, 28, 35, 24, 32, 27, 29, 23],
    "Gender": ["Male", "Female", "Male", "Female", "Male",
               "Male", "Female", "Male", "Female", "Male"],
    "Product": ["Laptop", "Mobile", "Shoes", "Laptop", "Watch",
                "Mobile", "Shoes", "Tablet", "Watch", "Laptop"],
    "Orders": [3, 5, 2, 4, 1, 6, 3, 2, 5, 4],
    "Amount": [50000, 15000, 3000, 45000, 5000,
               18000, 3500, 20000, 6000, 48000],
    "Visits": [10, 15, 8, 12, 5, 20, 9, 7, 14, 11]
}

df = pd.DataFrame(data)

print("\n===== E-COMMERCE CUSTOMER DATASET =====")
print(df)

print("\n===== DATASET INFORMATION =====")
print("Total Customers:", len(df))
print("Rows and Columns:", df.shape)
print("Column Names:", df.columns.tolist())

print("\n===== CUSTOMER ANALYSIS =====")
print("Total Orders:", df["Orders"].sum())
print("Total Purchase Amount:", df["Amount"].sum())
print("Average Purchase Amount:", df["Amount"].mean())
print("Highest Purchase:", df["Amount"].max())
print("Lowest Purchase:", df["Amount"].min())

print("\n===== GENDER-WISE CUSTOMER COUNT =====")
print(df["Gender"].value_counts())

print("\n===== GENDER-WISE PURCHASE ANALYSIS =====")
print(df.groupby("Gender")["Amount"].sum())

print("\n===== PRODUCT-WISE PURCHASE ANALYSIS =====")
print(df.groupby("Product")["Amount"].sum())

print("\n===== TOP 3 CUSTOMERS BY PURCHASE =====")
print(df.nlargest(3, "Amount")[["Name", "Product", "Amount"]])

print("\n===== FREQUENT CUSTOMERS =====")
print(df[df["Orders"] >= 4][["Name", "Orders"]])

print("\n===== HIGH VALUE CUSTOMERS =====")
print(df[df["Amount"] >= 20000][["Name", "Amount"]])

df["Customer_Type"] = np.where(
    df["Orders"] >= 4, "Regular Customer", "Occasional Customer"
)

print("\n===== CUSTOMER TYPE ANALYSIS =====")
print(df[["Name", "Orders", "Customer_Type"]])

df["Purchase_Category"] = np.where(
    df["Amount"] >= 20000, "High Value", "Low Value"
)

print("\n===== PURCHASE CATEGORY =====")
print(df[["Name", "Amount", "Purchase_Category"]])

print("\n===== SORTED CUSTOMER REPORT =====")
print(df.sort_values("Amount", ascending=False))

print("\n===== FINAL CUSTOMER SUMMARY =====")
print("Total Customers:", len(df))
print("Total Purchase Amount:", df["Amount"].sum())
print("Average Purchase:", round(df["Amount"].mean(), 2))
print("Most Valuable Customer:", df.loc[df["Amount"].idxmax(), "Name"])
print("Most Frequent Customer:", df.loc[df["Orders"].idxmax(), "Name"])

df.to_excel("(4)Ecommerce_Customer_Report.xlsx", index=False)

print("\nExcel Report Generated Successfully!")