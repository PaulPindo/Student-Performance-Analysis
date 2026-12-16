import pandas as pd
import numpy as np

# 1. CREATE STUDENT DATASET

data = {
    "Student_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "Name": ["Arun", "Priya", "Kumar", "Divya", "Manoj",
             "Ravi", "Sneha", "Vijay", "Anu", "Karthik"],
    "Department": ["BCA", "BBA", "BCA", "MBA", "BBA",
                   "MBA", "BCA", "BBA", "MBA", "BCA"],
    "Age": [21, 22, 20, 23, 21, 22, 20, 21, 23, 22],
    "Attendance": [85, 92, 65, 88, 72, 95, 80, 60, 90, 75],
    "Marks": [85, 92, 45, 88, 55, 95, 78, 35, 90, 68]
}

df = pd.DataFrame(data)

print("\n===== STUDENT DATASET =====")
print(df)

# 2. BASIC DATA INFORMATION

print("\n===== DATASET INFORMATION =====")
print("Total Students:", len(df))
print("Rows and Columns:", df.shape)
print("Column Names:", df.columns.tolist())

# 3. STATISTICAL ANALYSIS

print("\n===== MARKS ANALYSIS =====")
print("Total Marks:", df["Marks"].sum())
print("Average Marks:", df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())
print("Average Attendance:", df["Attendance"].mean())

# 4. PASS AND FAIL ANALYSIS

df["Result"] = np.where(df["Marks"] >= 50, "Pass", "Fail")

print("\n===== PASS AND FAIL REPORT =====")
print(df[["Name", "Marks", "Result"]])

print("Passed Students:", (df["Result"] == "Pass").sum())
print("Failed Students:", (df["Result"] == "Fail").sum())

pass_percentage = (df["Result"].eq("Pass").mean()) * 100
print("Pass Percentage:", pass_percentage, "%")

# 5. TOP 3 STUDENTS

print("\n===== TOP 3 STUDENTS =====")
top_students = df.nlargest(3, "Marks")
print(top_students[["Name", "Department", "Marks"]])

# 6. DEPARTMENT-WISE ANALYSIS

print("\n===== DEPARTMENT-WISE AVERAGE MARKS =====")
print(df.groupby("Department")["Marks"].mean())

print("\n===== DEPARTMENT-WISE STUDENT COUNT =====")
print(df["Department"].value_counts())

# 7. ATTENDANCE ANALYSIS

print("\n===== LOW ATTENDANCE STUDENTS =====")
print(df[df["Attendance"] < 75][["Name", "Attendance"]])

print("\n===== HIGH ATTENDANCE STUDENTS =====")
print(df[df["Attendance"] > 85][["Name", "Attendance"]])

# 8. GRADE ASSIGNMENT

def grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "Fail"

df["Grade"] = df["Marks"].apply(grade)

print("\n===== STUDENT GRADES =====")
print(df[["Name", "Marks", "Grade"]])

# 9. PERFORMANCE STATUS

df["Performance_Status"] = np.where(
    (df["Marks"] >= 80) & (df["Attendance"] >= 75),
    "Excellent",
    "Needs Improvement"
)

print("\n===== PERFORMANCE STATUS =====")
print(df[["Name", "Marks", "Attendance", "Performance_Status"]])

# 10. SORT STUDENTS BY MARKS

print("\n===== STUDENTS RANKED BY MARKS =====")
print(df.sort_values("Marks", ascending=False))

# 11. FINAL SUMMARY

print("\n===== FINAL STUDENT PERFORMANCE REPORT =====")
print("Total Students:", len(df))
print("Average Marks:", round(df["Marks"].mean(), 2))
print("Pass Percentage:", round(pass_percentage, 2), "%")
print("Topper:", df.loc[df["Marks"].idxmax(), "Name"])
print("Lowest Scorer:", df.loc[df["Marks"].idxmin(), "Name"])

# 12. EXPORT REPORT TO EXCEL

df.to_excel("(1)Student_Performance_Report.xlsx", index=False)

print("\nExcel Report Generated Successfully!")