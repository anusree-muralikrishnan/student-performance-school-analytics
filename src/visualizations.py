
import pandas as pd
import plotly.express as px
import os

# Locate project directory
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Load cleaned dataset
file_path = os.path.join(
    BASE_DIR,
    "data",
    "cleaned_student_performance.csv"
)

df = pd.read_csv(file_path)

# Create output directory
assets_path = os.path.join(BASE_DIR, "assets")
os.makedirs(assets_path, exist_ok=True)

print("Dataset loaded successfully!")
print("Total student records:", len(df))

print("\nAvailable columns:")
print(df.columns.tolist())



# =====================================
# CHART 1: CLASS-WISE PERFORMANCE
# =====================================

class_performance = df.groupby(
    "Class",
    as_index=False
)["Exam_Score"].mean()

class_performance["Exam_Score"] = (
    class_performance["Exam_Score"].round(2)
)

fig1 = px.bar(
    class_performance,
    x="Class",
    y="Exam_Score",
    title="Average Examination Score by Class",
    labels={
        "Exam_Score": "Average Exam Score",
        "Class": "Student Class"
    },
    color="Exam_Score",
    color_continuous_scale="Blues",
    text="Exam_Score"
)

fig1.update_layout(
    template="plotly_white",
    title_x=0.5,
    xaxis_title="Class",
    yaxis_title="Average Examination Score"
)

fig1.write_html(
    os.path.join(
        assets_path,
        "class_performance.html"
    )
)

print("\nClass performance chart created!")



# =====================================
# CHART 2: SUBJECT-WISE PERFORMANCE
# =====================================

subject_performance = df.groupby(
    "Subject",
    as_index=False
)["Exam_Score"].mean()

subject_performance["Exam_Score"] = (
    subject_performance["Exam_Score"].round(2)
)

fig2 = px.bar(
    subject_performance,
    x="Subject",
    y="Exam_Score",
    title="Average Examination Score by Subject",
    labels={
        "Exam_Score": "Average Exam Score",
        "Subject": "Subject"
    },
    color="Exam_Score",
    color_continuous_scale="Teal",
    text="Exam_Score"
)

fig2.update_layout(
    template="plotly_white",
    title_x=0.5,
    xaxis_title="Subject",
    yaxis_title="Average Examination Score"
)

fig2.write_html(
    os.path.join(
        assets_path,
        "subject_performance.html"
    )
)

print("Subject performance chart created!")



# =====================================
# CHART 3: ATTENDANCE DISTRIBUTION
# =====================================

fig3 = px.histogram(
    df,
    x="Attendance_Percentage",
    nbins=15,
    title="Student Attendance Distribution",
    labels={
        "Attendance_Percentage": "Attendance Percentage",
        "count": "Number of Students"
    },
    color_discrete_sequence=["#3984C6"]
)

fig3.update_layout(
    template="plotly_white",
    title_x=0.5,
    xaxis_title="Attendance Percentage",
    yaxis_title="Number of Student Records"
)

fig3.write_html(
    os.path.join(
        assets_path,
        "attendance_distribution.html"
    )
)

print("Attendance distribution chart created!")



# =====================================
# CHART 4: STUDENT PERFORMANCE CATEGORIES
# =====================================

def classify_performance(score):

    if score >= 85:
        return "Excellent"

    elif score >= 70:
        return "Good"

    elif score >= 50:
        return "Average"

    else:
        return "Needs Improvement"


# Assign categories to students
df["Performance_Category"] = df[
    "Exam_Score"
].apply(classify_performance)


# Count students in each category
category_counts = (
    df["Performance_Category"]
    .value_counts()
    .reset_index()
)

category_counts.columns = [
    "Performance_Category",
    "Number_Of_Records"
]


# Create donut chart
fig4 = px.pie(
    category_counts,
    names="Performance_Category",
    values="Number_Of_Records",
    title="Student Performance Distribution",
    hole=0.45,
    color="Performance_Category",
    color_discrete_map={
        "Excellent": "#2E8B57",
        "Good": "#4682B4",
        "Average": "#E5A000",
        "Needs Improvement": "#D9534F"
    }
)

fig4.update_traces(
    textposition="inside",
    textinfo="percent+label"
)

fig4.update_layout(
    template="plotly_white",
    title_x=0.5
)


# Save chart
fig4.write_html(
    os.path.join(
        assets_path,
        "performance_categories.html"
    )
)

print("Performance category chart created!")

print("\nPerformance Category Summary:")
print(category_counts)



# =====================================
# CHART 5: ATTENDANCE VS EXAM PERFORMANCE
# =====================================

fig5 = px.scatter(
    df,
    x="Attendance_Percentage",
    y="Exam_Score",
    color="Class",
    hover_data=[
        "Student_ID",
        "Subject",
        "Study_Hours_Per_Day",
        "Assignment_Score"
    ],
    title="Attendance vs Examination Performance",
    labels={
        "Attendance_Percentage": "Attendance Percentage",
        "Exam_Score": "Examination Score",
        "Class": "Student Class"
    }
)

fig5.update_layout(
    template="plotly_white",
    title_x=0.5,
    xaxis_title="Attendance Percentage",
    yaxis_title="Examination Score",
    legend_title="Class"
)

# Save interactive chart
fig5.write_html(
    os.path.join(
        assets_path,
        "attendance_exam_scatter.html"
    )
)

print("Attendance vs Exam chart created!")


# Calculate correlation
correlation = df[
    "Attendance_Percentage"
].corr(df["Exam_Score"])

print("\nAttendance and Exam Score Correlation:")
print(round(correlation, 3))
