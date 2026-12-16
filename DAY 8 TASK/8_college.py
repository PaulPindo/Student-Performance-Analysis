import pandas as pd
import numpy as np

data = {
    "Student_ID": [701, 702, 703, 704, 705, 706, 707, 708, 709, 710],
    "Name": ["Arun", "Priya", "Kumar", "Divya", "Manoj",
             "Ravi", "Sneha", "Vijay", "Anu", "Karthik"],
    "Department": ["CSE", "ECE", "CSE", "IT", "EEE",
                   "CSE", "IT", "ECE", "EEE", "CSE"],
    "CGPA": [8.5, 9.0, 6.5, 8.8, 7.2, 9.2, 8.0, 6.8, 7.5, 8.2],
    "Aptitude_Score": [85, 90, 60, 88, 65, 95, 80, 55, 70, 82],
    "Technical_Score": [90, 95, 55, 92, 68, 98, 85, 50, 72, 88],
    "Placement_Status": ["Placed", "Placed", "Not Placed", "Placed",
                         "Not Placed", "Placed", "Placed", "Not Placed",
                         "Placed", "Placed"],
    "Package_LPA": [5.0, 8.0, 0, 6.0, 0, 10.0, 4.5, 0, 3.5, 5.5]
}

df = pd.DataFrame(data)

print("\n===== COLLEGE PLACEMENT DATASET =====")
print(df)

print("\n===== DATASET INFORMATION =====")
print("Total Students:", len(df))
print("Rows and Columns:", df.shape)
print("Column Names:", df.columns.tolist())

print("\n===== PLACEMENT ANALYSIS =====")
placed = (df["Placement_Status"] == "Placed").sum()
not_placed = (df["Placement_Status"] == "Not Placed").sum()

print("Total Students:", len(df))
print("Placed Students:", placed)
print("Not Placed Students:", not_placed)

placement_percentage = (placed / len(df)) * 100

print("Placement Percentage:", placement_percentage, "%")

print("\n===== CGPA ANALYSIS =====")
print("Average CGPA:", df["CGPA"].mean())
print("Highest CGPA:", df["CGPA"].max())
print("Lowest CGPA:", df["CGPA"].min())

print("\n===== DEPARTMENT-WISE STUDENT COUNT =====")
print(df["Department"].value_counts())

print("\n===== DEPARTMENT-WISE PLACEMENT COUNT =====")
print(df.groupby("Department")["Placement_Status"].apply(
    lambda x: (x == "Placed").sum()
))

print("\n===== PACKAGE ANALYSIS =====")
placed_students = df[df["Placement_Status"] == "Placed"]

print("Average Package:", placed_students["Package_LPA"].mean())
print("Highest Package:", placed_students["Package_LPA"].max())
print("Lowest Package:", placed_students["Package_LPA"].min())

print("\n===== TOP 3 PLACED STUDENTS =====")
print(placed_students.nlargest(3, "Package_LPA")[
    ["Name", "Department", "Package_LPA"]
])

print("\n===== HIGH CGPA STUDENTS =====")
print(df[df["CGPA"] >= 8.5][["Name", "CGPA"]])

print("\n===== STUDENTS NEEDING IMPROVEMENT =====")
print(df[df["Technical_Score"] < 60][["Name", "Technical_Score"]])

df["Performance_Status"] = np.where(
    (df["CGPA"] >= 8.0) & (df["Technical_Score"] >= 70),
    "Good", "Needs Improvement"
)

print("\n===== STUDENT PERFORMANCE =====")
print(df[["Name", "CGPA", "Technical_Score", "Performance_Status"]])

print("\n===== SORTED PLACEMENT REPORT =====")
print(df.sort_values("Package_LPA", ascending=False))

print("\n===== FINAL PLACEMENT SUMMARY =====")
print("Total Students:", len(df))
print("Placed Students:", placed)
print("Placement Percentage:", round(placement_percentage, 2), "%")
print("Average Package:", round(placed_students["Package_LPA"].mean(), 2))
print("Highest Package Student:",
      df.loc[df["Package_LPA"].idxmax(), "Name"])

df.to_excel("(8)College_Placement_Report.xlsx", index=False)

print("\nExcel Report Generated Successfully!")