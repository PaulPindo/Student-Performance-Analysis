import pandas as pd
import numpy as np

data = {
    "Patient_ID": [401, 402, 403, 404, 405, 406, 407, 408, 409, 410],
    "Name": ["Arun", "Priya", "Kumar", "Divya", "Manoj",
             "Ravi", "Sneha", "Vijay", "Anu", "Karthik"],
    "Age": [25, 45, 60, 35, 50, 30, 65, 40, 55, 28],
    "Gender": ["Male", "Female", "Male", "Female", "Male",
               "Male", "Female", "Male", "Female", "Male"],
    "Disease": ["Fever", "Diabetes", "BP", "Fever", "Heart Disease",
                "Asthma", "Diabetes", "Fever", "BP", "Asthma"],
    "Days_Admitted": [2, 5, 7, 3, 10, 4, 6, 2, 8, 3],
    "Treatment_Cost": [3000, 15000, 12000, 2500, 30000,
                       8000, 18000, 3500, 14000, 7000]
}

df = pd.DataFrame(data)

print("\n===== HOSPITAL PATIENT DATASET =====")
print(df)

print("\n===== DATASET INFORMATION =====")
print("Total Patients:", len(df))
print("Rows and Columns:", df.shape)
print("Column Names:", df.columns.tolist())

print("\n===== PATIENT ANALYSIS =====")
print("Total Treatment Cost:", df["Treatment_Cost"].sum())
print("Average Treatment Cost:", df["Treatment_Cost"].mean())
print("Highest Treatment Cost:", df["Treatment_Cost"].max())
print("Lowest Treatment Cost:", df["Treatment_Cost"].min())

print("\n===== AGE ANALYSIS =====")
print("Average Patient Age:", df["Age"].mean())
print("Oldest Patient:", df["Age"].max())
print("Youngest Patient:", df["Age"].min())

print("\n===== DISEASE-WISE PATIENT COUNT =====")
print(df["Disease"].value_counts())

print("\n===== DISEASE-WISE TREATMENT COST =====")
print(df.groupby("Disease")["Treatment_Cost"].sum())

print("\n===== GENDER-WISE PATIENT COUNT =====")
print(df["Gender"].value_counts())

print("\n===== TOP 3 TREATMENT COSTS =====")
print(df.nlargest(3, "Treatment_Cost")[["Name", "Disease", "Treatment_Cost"]])

print("\n===== PATIENTS ABOVE AGE 50 =====")
print(df[df["Age"] > 50][["Name", "Age", "Disease"]])

print("\n===== PATIENTS WITH LONG ADMISSION =====")
print(df[df["Days_Admitted"] >= 5][["Name", "Days_Admitted"]])

df["Cost_Category"] = np.where(
    df["Treatment_Cost"] >= 10000, "High Cost", "Normal Cost"
)

print("\n===== TREATMENT COST CATEGORY =====")
print(df[["Name", "Treatment_Cost", "Cost_Category"]])

df["Admission_Status"] = np.where(
    df["Days_Admitted"] >= 5, "Long Stay", "Short Stay"
)

print("\n===== ADMISSION STATUS =====")
print(df[["Name", "Days_Admitted", "Admission_Status"]])

print("\n===== SORTED PATIENT REPORT =====")
print(df.sort_values("Treatment_Cost", ascending=False))

print("\n===== FINAL HOSPITAL SUMMARY =====")
print("Total Patients:", len(df))
print("Average Treatment Cost:", round(df["Treatment_Cost"].mean(), 2))
print("Average Admission Days:", round(df["Days_Admitted"].mean(), 2))
print("Highest Cost Patient:", df.loc[df["Treatment_Cost"].idxmax(), "Name"])
print("Most Common Disease:", df["Disease"].mode()[0])

df.to_excel("(5)Hospital_Patient_Report.xlsx", index=False)

print("\nExcel Report Generated Successfully!")