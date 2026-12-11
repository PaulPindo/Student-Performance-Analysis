
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("../Dataset/Employee_Attrition_Cleaned.csv")

print("Dataset Loaded Successfully")

print(df.head())

print("Dataset Shape:")
print(df.shape)

print("Column Names:")
print(df.columns.tolist())

print("Missing Values:")
print(df.isnull().sum())

total_employees = len(df)

attrition_count = (df["Attrition"] == "Yes").sum()

attrition_rate = (attrition_count / total_employees) * 100

print("Total Employees:", total_employees)
print("Employees Left:", attrition_count)
print("Attrition Rate:", round(attrition_rate, 2), "%")

department_analysis = df.groupby("Department")["Attrition"].apply(
    lambda x: (x == "Yes").sum()
)

print("Department-wise Attrition:")
print(department_analysis)

age_analysis = df[df["Attrition"] == "Yes"].groupby("Age").size()

print("Age-wise Attrition:")
print(age_analysis)

plt.figure(figsize=(8, 5))

sns.boxplot(data=df, x="Attrition", y="MonthlyIncome")

plt.title("Monthly Income vs Employee Attrition")
plt.xlabel("Attrition")
plt.ylabel("Monthly Income")

plt.tight_layout()
plt.savefig("../Dataset/Income_Attrition.png")
plt.show()

department_counts = df[df["Attrition"] == "Yes"].groupby("Department").size()

plt.figure(figsize=(9, 5))

department_counts.plot(kind="bar")

plt.title("Department-wise Employee Attrition")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("../Dataset/Department_Attrition.png")
plt.show()

gender_counts = df[df["Attrition"] == "Yes"].groupby("Gender").size()

plt.figure(figsize=(7, 5))

gender_counts.plot(kind="pie", autopct="%1.1f%%")

plt.title("Gender-wise Employee Attrition")
plt.ylabel("")

plt.savefig("../Dataset/Gender_Attrition.png")
plt.show()

age_counts = df[df["Attrition"] == "Yes"].groupby("Age").size()

plt.figure(figsize=(10, 5))

age_counts.plot(kind="line", marker="o")

plt.title("Age-wise Employee Attrition")
plt.xlabel("Age")
plt.ylabel("Number of Employees")

plt.tight_layout()
plt.savefig("../Dataset/Age_Attrition.png")
plt.show()

plt.figure(figsize=(8, 5))

sns.boxplot(data=df, x="Attrition", y="MonthlyIncome")

plt.title("Monthly Income vs Employee Attrition")
plt.xlabel("Attrition")
plt.ylabel("Monthly Income")

plt.tight_layout()
plt.savefig("../Dataset/Income_Attrition.png")
plt.show()
