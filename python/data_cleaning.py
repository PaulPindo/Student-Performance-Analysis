
import os
import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT = os.path.join(BASE, "data", "student_performance.xlsx")
OUTPUT = os.path.join(BASE, "data", "cleaned_student_data.xlsx")

df = pd.read_excel(INPUT, sheet_name="Raw_Data")

# Clean column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace(r"[^a-z0-9_]", "", regex=True)
)

# Rename columns to standard names
df = df.rename(columns={
    "exam_marks": "exam_marks_out_of_100",
    "attendance_percent": "attendance_percentage",
    "assignment_completion_percent": "assignment_completion"
})

# Remove duplicate students
df = df.drop_duplicates(subset=["student_id"])

# Convert numeric columns
numeric_columns = [
    "attendance_percentage",
    "exam_marks_out_of_100",
    "study_hours_per_day",
    "assignment_completion"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Clean exam attendance
df["exam_attended"] = (
    df["exam_attended"].astype(str).str.strip().str.title()
)

# Set marks as blank for absent students
df.loc[
    df["exam_attended"] == "No",
    "exam_marks_out_of_100"
] = None

# Create exam status
df["exam_status"] = df["exam_attended"].map({
    "Yes": "Attended",
    "No": "Absent"
})

# Calculate result
df["result"] = "Pending"

attended = df["exam_attended"] == "Yes"
absent = df["exam_attended"] == "No"

df.loc[absent, "result"] = "Absent"

df.loc[
    attended & (df["exam_marks_out_of_100"] >= 40),
    "result"
] = "Pass"

df.loc[
    attended & (df["exam_marks_out_of_100"] < 40),
    "result"
] = "Fail"

# Calculate performance level
df["performance_level"] = "Not Applicable"

valid_marks = attended & df["exam_marks_out_of_100"].notna()

df.loc[
    valid_marks & (df["exam_marks_out_of_100"] >= 50),
    "performance_level"
] = "Normal"

df.loc[
    valid_marks & (df["exam_marks_out_of_100"] < 50),
    "performance_level"
] = "Low"

# Save cleaned data
df.to_excel(OUTPUT, index=False)

print("DATA CLEANING COMPLETED")
print(df.to_string(index=False))
print("\nSaved:", OUTPUT)
