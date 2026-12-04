
import pandas as pd
import numpy as np
import os

# Make results reproducible
np.random.seed(42)

# Number of fictional students
number_of_students = 500

# Generate student information
student_ids = [
    f"STU{i:03d}" for i in range(1, number_of_students + 1)
]

classes = np.random.choice(
    ["Grade 8", "Grade 9", "Grade 10", "Grade 11", "Grade 12"],
    number_of_students
)

genders = np.random.choice(
    ["Male", "Female"],
    number_of_students
)

subjects = np.random.choice(
    ["Mathematics", "Science", "English", "Computer Science"],
    number_of_students
)

# Generate academic information
attendance = np.random.randint(
    50, 101, number_of_students
)

study_hours = np.round(
    np.random.uniform(1, 8, number_of_students), 1
)

assignment_score = np.random.randint(
    35, 101, number_of_students
)

# Generate examination scores
exam_score = (
    0.35 * assignment_score
    + 0.25 * attendance
    + 3.5 * study_hours
    + np.random.normal(0, 10, number_of_students)
)

exam_score = np.clip(exam_score, 0, 100).round(1)

# Create DataFrame
data = pd.DataFrame({
    "Student_ID": student_ids,
    "Class": classes,
    "Gender": genders,
    "Subject": subjects,
    "Attendance_Percentage": attendance,
    "Study_Hours_Per_Day": study_hours,
    "Assignment_Score": assignment_score,
    "Exam_Score": exam_score
})

# Save dataset
output_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "student_performance.csv"
)

data.to_csv(output_path, index=False)

print("Dataset generated successfully!")
print("Total students:", len(data))
print("\nFirst five records:")
print(data.head())

print("\nDataset information:")
data.info()
