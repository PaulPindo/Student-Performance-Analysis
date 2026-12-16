import pandas as pd
import numpy as np

data = {
    "Employee_ID": [201, 202, 203, 204, 205, 206, 207, 208, 209, 210],
    "Name": ["Arun", "Priya", "Kumar", "Divya", "Manoj",
             "Ravi", "Sneha", "Vijay", "Anu", "Karthik"],
    "Department": ["IT", "HR", "Sales", "IT", "Finance",
                   "Sales", "HR", "IT", "Finance", "Sales"],
    "Age": [25, 28, 30, 26, 35, 32, 27, 29, 31, 24],
    "Salary": [35000, 30000, 40000, 45000, 50000,
               38000, 32000, 55000, 48000, 28000],
    "Experience": [2, 4, 5, 3, 8, 6, 3, 7, 6, 1],
    "Performance": [85, 75, 90, 95, 80, 70, 88, 92, 78, 65]
}

df = pd.DataFrame(data)

print("\n===== EMPLOYEE DATASET =====")
print(df)

print("\n===== DATASET INFORMATION =====")
print("Total Employees:", len(df))
print("Rows and Columns:", df.shape)
print("Column Names:", df.columns.tolist())

print("\n===== SALARY ANALYSIS =====")
print("Total Salary:", df["Salary"].sum())
print("Average Salary:", df["Salary"].mean())
print("Highest Salary:", df["Salary"].max())
print("Lowest Salary:", df["Salary"].min())

print("\n===== EXPERIENCE ANALYSIS =====")
print("Average Experience:", df["Experience"].mean())
print("Highest Experience:", df["Experience"].max())
print("Lowest Experience:", df["Experience"].min())

print("\n===== DEPARTMENT-WISE EMPLOYEE COUNT =====")
print(df["Department"].value_counts())

print("\n===== DEPARTMENT-WISE AVERAGE SALARY =====")
print(df.groupby("Department")["Salary"].mean())

print("\n===== TOP 3 HIGHEST PAID EMPLOYEES =====")
print(df.nlargest(3, "Salary")[["Name", "Department", "Salary"]])

print("\n===== EXPERIENCED EMPLOYEES =====")
print(df[df["Experience"] >= 5][["Name", "Experience"]])

print("\n===== LOW SALARY EMPLOYEES =====")
print(df[df["Salary"] < 35000][["Name", "Salary"]])

df["Performance_Status"] = np.where(
    df["Performance"] >= 80, "Good", "Needs Improvement"
)

print("\n===== EMPLOYEE PERFORMANCE =====")
print(df[["Name", "Performance", "Performance_Status"]])

df["Experience_Level"] = np.where(
    df["Experience"] >= 5, "Experienced", "Fresher"
)

print("\n===== EXPERIENCE LEVEL =====")
print(df[["Name", "Experience", "Experience_Level"]])

print("\n===== SORTED EMPLOYEE SALARY =====")
print(df.sort_values("Salary", ascending=False))

print("\n===== FINAL HR SUMMARY =====")
print("Total Employees:", len(df))
print("Average Salary:", round(df["Salary"].mean(), 2))
print("Average Performance:", round(df["Performance"].mean(), 2))
print("Highest Paid Employee:", df.loc[df["Salary"].idxmax(), "Name"])
print("Most Experienced Employee:", df.loc[df["Experience"].idxmax(), "Name"])

df.to_excel("(3)Employee_HR_Analytics_Report.xlsx", index=False)

print("\nExcel Report Generated Successfully!")