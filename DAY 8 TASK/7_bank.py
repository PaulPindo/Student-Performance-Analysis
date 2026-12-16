import pandas as pd
import numpy as np

data = {
    "Transaction_ID": [601, 602, 603, 604, 605, 606, 607, 608, 609, 610],
    "Customer": ["Arun", "Priya", "Kumar", "Divya", "Manoj",
                 "Ravi", "Sneha", "Vijay", "Anu", "Karthik"],
    "Account_Type": ["Savings", "Current", "Savings", "Savings", "Current",
                     "Savings", "Current", "Savings", "Current", "Savings"],
    "Transaction_Type": ["Deposit", "Withdrawal", "Deposit", "Withdrawal",
                         "Deposit", "Transfer", "Withdrawal", "Deposit",
                         "Transfer", "Withdrawal"],
    "Amount": [10000, 5000, 20000, 3000, 15000,
               8000, 12000, 25000, 6000, 4000],
    "Balance": [50000, 30000, 70000, 25000, 60000,
                40000, 35000, 80000, 45000, 20000]
}

df = pd.DataFrame(data)

print("\n===== BANKING TRANSACTION DATASET =====")
print(df)

print("\n===== DATASET INFORMATION =====")
print("Total Transactions:", len(df))
print("Rows and Columns:", df.shape)
print("Column Names:", df.columns.tolist())

print("\n===== TRANSACTION ANALYSIS =====")
print("Total Transaction Amount:", df["Amount"].sum())
print("Average Transaction:", df["Amount"].mean())
print("Highest Transaction:", df["Amount"].max())
print("Lowest Transaction:", df["Amount"].min())

print("\n===== TRANSACTION TYPE COUNT =====")
print(df["Transaction_Type"].value_counts())

print("\n===== TRANSACTION TYPE-WISE AMOUNT =====")
print(df.groupby("Transaction_Type")["Amount"].sum())

print("\n===== ACCOUNT TYPE ANALYSIS =====")
print(df.groupby("Account_Type")["Amount"].sum())

print("\n===== TOP 3 TRANSACTIONS =====")
print(df.nlargest(3, "Amount")[["Customer", "Transaction_Type", "Amount"]])

print("\n===== HIGH VALUE TRANSACTIONS =====")
print(df[df["Amount"] >= 15000][["Customer", "Amount"]])

print("\n===== LOW VALUE TRANSACTIONS =====")
print(df[df["Amount"] < 5000][["Customer", "Amount"]])

df["Transaction_Status"] = np.where(
    df["Amount"] >= 10000, "High Value", "Normal Value"
)

print("\n===== TRANSACTION STATUS =====")
print(df[["Customer", "Amount", "Transaction_Status"]])

df["Balance_Status"] = np.where(
    df["Balance"] >= 50000, "High Balance", "Low Balance"
)

print("\n===== CUSTOMER BALANCE STATUS =====")
print(df[["Customer", "Balance", "Balance_Status"]])

print("\n===== SORTED TRANSACTION REPORT =====")
print(df.sort_values("Amount", ascending=False))

print("\n===== FINAL BANKING SUMMARY =====")
print("Total Transactions:", len(df))
print("Total Transaction Amount:", df["Amount"].sum())
print("Average Transaction:", round(df["Amount"].mean(), 2))
print("Highest Transaction Customer:",
      df.loc[df["Amount"].idxmax(), "Customer"])
print("Highest Balance Customer:",
      df.loc[df["Balance"].idxmax(), "Customer"])

df.to_excel("(7)Banking_Transaction_Report.xlsx", index=False)

print("\nExcel Report Generated Successfully!")