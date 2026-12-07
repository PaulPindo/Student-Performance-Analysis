
import os
import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT = os.path.join(BASE, "data", "cleaned_student_data.xlsx")

df = pd.read_excel(INPUT)

print("STUDENT PERFORMANCE ANALYSIS")
print("-----------------------------")

total_students = len(df)

attended = df[df["exam_status"] == "Attended"]
absent = df[df["exam_status"] == "Absent"]

passed = attended[attended["result"] == "Pass"]
failed = attended[attended["result"] == "Fail"]

low_performance = attended[
    attended["performance_level"] == "Low"
]

print("Total Students:", total_students)
print("Exam Attended:", len(attended))
print("Absent Students:", len(absent))
print("Passed Students:", len(passed))
print("Failed Students:", len(failed))
print("Low Performance Students:", len(low_performance))

if len(attended) > 0:
    pass_percentage = len(passed) / len(attended) * 100
    average_marks = attended["exam_marks_out_of_100"].mean()
else:
    pass_percentage = 0
    average_marks = 0

print("\nPASS PERCENTAGE:", round(pass_percentage, 2), "%")
print("AVERAGE MARKS:", round(average_marks, 2))

print("\nSTUDENT-WISE PERFORMANCE")
print(
    df[
        [
            "student_id",
            "student_name",
            "exam_marks_out_of_100",
            "result",
            "performance_level"
        ]
    ]
)

print("\nANALYSIS COMPLETED")
