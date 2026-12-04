
import pandas as pd
import numpy as np
import os

# Locate the project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load the student dataset
file_path = os.path.join(
    BASE_DIR, "data", "student_performance.csv"
)

df = pd.read_csv(file_path)

# Display the dataset
print("\n========== STUDENT DATASET ==========")
print(df.head())

# Total number of records
print("\nTotal Records:", len(df))

# Number of columns
print("Total Columns:", len(df.columns))

# Dataset shape
print("\nDataset Shape:")
print(df.shape)

# Column information
print("\nDataset Information:")
df.info()

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())


print("\n========== DATA CLEANING ==========")

# 1. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 2. Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# 3. Check duplicate student IDs
print("\nDuplicate Student IDs:")
print(df["Student_ID"].duplicated().sum())

# 4. Remove duplicate records
df = df.drop_duplicates()

# 5. Remove records with missing values
df = df.dropna()

# 6. Remove invalid attendance values
df = df[
    df["Attendance_Percentage"].between(0, 100)
]

# 7. Remove invalid examination scores
df = df[
    df["Exam_Score"].between(0, 100)
]

# 8. Remove invalid assignment scores
df = df[
    df["Assignment_Score"].between(0, 100)
]

# 9. Remove invalid study hours
df = df[
    df["Study_Hours_Per_Day"].between(0, 24)
]

print("\nCleaning Completed!")
print("Records after cleaning:", len(df))

print("\nRemaining Missing Values:")
print(df.isnull().sum())


print("\n========== PERFORMANCE ANALYSIS ==========")

# Average examination score
average_score = df["Exam_Score"].mean()

# Average attendance
average_attendance = df["Attendance_Percentage"].mean()

# Average assignment score
average_assignment = df["Assignment_Score"].mean()

# Highest examination score
highest_score = df["Exam_Score"].max()

# Lowest examination score
lowest_score = df["Exam_Score"].min()

# Median examination score
median_score = df["Exam_Score"].median()

# Total students
total_students = df["Student_ID"].nunique()

print("Total Students:", total_students)

print("Average Exam Score:", round(average_score, 2))

print("Average Attendance:", round(average_attendance, 2), "%")

print("Average Assignment Score:", round(average_assignment, 2))

print("Highest Exam Score:", highest_score)

print("Lowest Exam Score:", lowest_score)

print("Median Exam Score:", median_score)

print("\n========== TOP PERFORMERS ==========")

top_students = df.sort_values(
    by="Exam_Score",
    ascending=False
)

print(top_students[
    ["Student_ID", "Class", "Subject", "Exam_Score"]
].head(10))

print("\n========== STUDENTS NEEDING SUPPORT ==========")

students_needing_support = df[
    (df["Attendance_Percentage"] < 75) &
    (df["Exam_Score"] < 40)
]

print(students_needing_support[
    ["Student_ID", "Class", "Attendance_Percentage", "Exam_Score"]
])

print(
    "\nStudents requiring support:",
    len(students_needing_support)
)

print("\n========== CLASS-WISE PERFORMANCE ==========")

class_performance = df.groupby("Class")[
    "Exam_Score"
].mean().round(2)

print(class_performance.sort_values(ascending=False))

print("\n========== SUBJECT-WISE PERFORMANCE ==========")

subject_performance = df.groupby("Subject")[
    "Exam_Score"
].mean().round(2)

print(subject_performance.sort_values(ascending=False))

print("\n========== ATTENDANCE BY CLASS ==========")

attendance_by_class = df.groupby("Class")[
    "Attendance_Percentage"
].mean().round(2)

print(attendance_by_class)

print("\n========== ATTENDANCE CORRELATION ==========")

correlation = df[
    "Attendance_Percentage"
].corr(df["Exam_Score"])

print("Attendance and Exam Score Correlation:", round(correlation, 3))


import matplotlib.pyplot as plt
import seaborn as sns

# Set graph appearance
sns.set_theme(style="whitegrid")

# Create output directory
os.makedirs(
    os.path.join(BASE_DIR, "assets"),
    exist_ok=True
)

# 1. Class-wise performance graph
plt.figure(figsize=(9, 5))

sns.barplot(
    x=class_performance.index,
    y=class_performance.values
)

plt.title("Average Examination Score by Class")
plt.xlabel("Class")
plt.ylabel("Average Exam Score")
plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "assets", "class_performance.png")
)

plt.show()
plt.close()

# 2. Subject-wise performance graph
plt.figure(figsize=(9, 5))

sns.barplot(
    x=subject_performance.index,
    y=subject_performance.values
)

plt.title("Average Examination Score by Subject")
plt.xlabel("Subject")
plt.ylabel("Average Exam Score")
plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "assets", "subject_performance.png")
)

plt.show()
plt.close()

# 3. Attendance vs exam score
plt.figure(figsize=(9, 5))

sns.scatterplot(
    data=df,
    x="Attendance_Percentage",
    y="Exam_Score",
    alpha=0.7
)

plt.title("Attendance vs Examination Performance")
plt.xlabel("Attendance Percentage")
plt.ylabel("Examination Score")
plt.tight_layout()

plt.savefig(
    os.path.join(BASE_DIR, "assets", "attendance_vs_exam.png")
)

plt.show()
plt.close()

print("\nAll graphs saved successfully!")


cleaned_path = os.path.join(
    BASE_DIR,
    "data",
    "cleaned_student_performance.csv"
)

df.to_csv(cleaned_path, index=False)

print("\nCleaned dataset saved successfully!")