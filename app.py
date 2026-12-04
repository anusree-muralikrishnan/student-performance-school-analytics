
import streamlit as st
import pandas as pd
import os
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="School Analytics Dashboard",
    layout="wide"
)


# Custom Dashboard Styling
st.markdown("""
<style>

/* Main dashboard background */
.stApp {
    background-color: #F7F9FC;
}

/* Main headings */
h1, h2, h3 {
    color: #183153;
}

/* KPI metric cards */
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 10px;
    border: 1px solid #E1E7EF;
    box-shadow: 0px 2px 5px rgba(0,0,0,0.04);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #EDF2F8;
}

/* Data tables */
[data-testid="stDataFrame"] {
    border: 1px solid #E1E7EF;
    border-radius: 8px;
}

/* Buttons */
.stDownloadButton button {
    background-color: #24476B;
    color: white;
    border-radius: 7px;
    border: none;
}

.stDownloadButton button:hover {
    background-color: #183153;
    color: white;
}

</style>
""", unsafe_allow_html=True)



# Locate project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load dataset
file_path = os.path.join(
    BASE_DIR,
    "data",
    "cleaned_student_performance.csv"
)

df = pd.read_csv(file_path)

# Dashboard heading
st.title("Student Performance & School Analytics")

st.markdown("### Welcome to the School Analytics Dashboard")

st.write(
    "Monitor student academic performance, "
    "attendance and subject-wise results."
)


# Dataset information
st.success("Dataset loaded successfully!")

# KPI calculations

# Sidebar filters
st.sidebar.title("Dashboard Filters")

class_options = ["All"] + sorted(df["Class"].unique().tolist())
subject_options = ["All"] + sorted(df["Subject"].unique().tolist())

selected_class = st.sidebar.selectbox(
    "Select Class",
    class_options
)

selected_subject = st.sidebar.selectbox(
    "Select Subject",
    subject_options
)

# Apply filters
filtered_df = df.copy()

if selected_class != "All":
    filtered_df = filtered_df[
        filtered_df["Class"] == selected_class
    ]

if selected_subject != "All":
    filtered_df = filtered_df[
        filtered_df["Subject"] == selected_subject
    ]

# KPI calculations using filtered data
total_students = filtered_df["Student_ID"].nunique()
average_score = filtered_df["Exam_Score"].mean()
average_attendance = filtered_df["Attendance_Percentage"].mean()
total_records = len(filtered_df)

# KPI dashboard cards
st.subheader("School Performance Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Students", total_students)

with col2:
    st.metric("Average Exam Score", f"{average_score:.2f}")

with col3:
    st.metric("Average Attendance", f"{average_attendance:.2f}%")

with col4:
    st.metric("Total Records", total_records)

# Filtered student data
st.subheader("Student Performance Data")

st.write(f"Showing {len(filtered_df)} records")

st.dataframe(
    filtered_df.head(10),
    use_container_width=True
)



# Subject-wise Performance Chart
st.subheader("Subject-wise Average Exam Score")

subject_performance = (
    filtered_df.groupby("Subject")["Exam_Score"]
    .mean()
    .reset_index()
)

fig = px.bar(
    subject_performance,
    x="Subject",
    y="Exam_Score",
    color="Subject",
    text_auto=".2f",
    title="Average Exam Score by Subject",
    labels={
        "Exam_Score": "Average Exam Score",
        "Subject": "Subject"
    }
)


fig.update_layout(
    yaxis_range=[0, 100],
    showlegend=False,
    template="plotly_white",
    height=400,
    margin=dict(l=40, r=30, t=60, b=40)
)

st.plotly_chart(fig, use_container_width=True)




# Attendance Distribution Chart

# Attendance Distribution Chart
st.subheader("Student Attendance Distribution")

fig_attendance = px.histogram(
    filtered_df,
    x="Attendance_Percentage",
    title="Distribution of Student Attendance",
    labels={
        "Attendance_Percentage": "Attendance (%)",
        "count": "Number of Records"
    }
)

# Set fixed attendance intervals of 10%
fig_attendance.update_traces(
    xbins=dict(
        start=0,
        end=100,
        size=10
    ),
    marker=dict(
        color="#5279BD",
        line=dict(
            color="black",
            width=1
        )
    )
)

fig_attendance.update_layout(
    template="plotly_white",
    title=dict(
        text="Distribution of Student Attendance",
        x=0.5,
        xanchor="center"
    ),
    xaxis=dict(
        title="Attendance (%)",
        range=[0, 100],
        dtick=10,
        showgrid=False,
        showline=True,
        linecolor="black"
    ),
    yaxis=dict(
        title="Number of Records",
        showgrid=True,
        gridcolor="#D9D9D9",
        rangemode="tozero"
    ),
    bargap=0,
    height=420,
    showlegend=False,
    margin=dict(l=60, r=30, t=70, b=60)
)

st.plotly_chart(
    fig_attendance,
    use_container_width=True
)


# Attendance vs Exam Score
st.subheader("Attendance vs Academic Performance")

fig_scatter = px.scatter(
    filtered_df,
    x="Attendance_Percentage",
    y="Exam_Score",
    color="Class",
    hover_data=["Student_ID", "Subject"],
    title="Relationship Between Attendance and Exam Scores",
    labels={
        "Attendance_Percentage": "Attendance (%)",
        "Exam_Score": "Exam Score"
    }
)

fig_scatter.update_layout(
    template="plotly_white",
    xaxis_range=[0, 100],
    yaxis_range=[0, 100]
)

st.plotly_chart(
    fig_scatter,
    use_container_width=True
)




# Student Performance Categories
st.subheader("Student Performance Categories")

category_df = filtered_df.copy()

category_df["Performance_Category"] = pd.cut(
    category_df["Exam_Score"],
    bins=[-float("inf"), 50, 70, 85, float("inf")],
    labels=[
        "Needs Improvement",
        "Average",
        "Good",
        "Excellent"
    ],
    right=False
)

category_counts = (
    category_df["Performance_Category"]
    .value_counts()
    .reset_index()
)

category_counts.columns = [
    "Performance Category",
    "Number of Records"
]

fig_donut = px.pie(
    category_counts,
    names="Performance Category",
    values="Number of Records",
    hole=0.5,
    title="Distribution of Performance Categories"
)

fig_donut.update_traces(
    textposition="inside",
    textinfo="percent+label"
)

fig_donut.update_layout(
    template="plotly_white"
)

st.plotly_chart(
    fig_donut,
    use_container_width=True
)



# Students Requiring Academic Support
st.subheader("Students Requiring Academic Support")

# Identify records with low exam scores or attendance
support_df = filtered_df[
    (filtered_df["Exam_Score"] < 50) |
    (filtered_df["Attendance_Percentage"] < 75)
].copy()

# Identify the reason for support
def identify_support_reason(row):
    reasons = []

    if row["Exam_Score"] < 50:
        reasons.append("Low Exam Score")

    if row["Attendance_Percentage"] < 75:
        reasons.append("Low Attendance")

    return ", ".join(reasons)

support_df["Support Reason"] = support_df.apply(
    identify_support_reason,
    axis=1
)

# Display results

# Academic support summary
total_support_records = len(support_df)
unique_support_students = support_df["Student_ID"].nunique()

low_score_records = (
    support_df["Exam_Score"] < 50
).sum()

low_attendance_records = (
    support_df["Attendance_Percentage"] < 75
).sum()

st.write("### Academic Support Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Support Records", total_support_records)
col2.metric("Unique Students", unique_support_students)
col3.metric("Low Exam Scores", low_score_records)
col4.metric("Low Attendance", low_attendance_records)


if not support_df.empty:
    st.dataframe(
        support_df[
            [
                "Student_ID",
                "Class",
                "Subject",
                "Attendance_Percentage",
                "Exam_Score",
                "Support Reason"
            ]
        ],
        use_container_width=True
    )
else:
    st.success("No records currently meet the support criteria.")


# Download Academic Support Report
st.subheader("Download Academic Support Report")

support_csv = support_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Support Report (CSV)",
    data=support_csv,
    file_name="academic_support_report.csv",
    mime="text/csv"
)


# Automated Performance Insights
st.subheader("Academic Performance Insights")

if not filtered_df.empty:

    subject_scores = (
        filtered_df.groupby("Subject")["Exam_Score"]
        .mean()
        .sort_values(ascending=False)
    )

    overall_average = filtered_df["Exam_Score"].mean()
    attendance_average = filtered_df["Attendance_Percentage"].mean()

    best_subject = subject_scores.idxmax()
    best_score = subject_scores.max()

    lowest_subject = subject_scores.idxmin()
    lowest_score = subject_scores.min()

    col1, col2 = st.columns(2)

    with col1:
        st.success(
            f"**Strongest Subject:** {best_subject}\n\n"
            f"Average Exam Score: {best_score:.2f}"
        )

    with col2:
        st.warning(
            f"**Subject Needing Attention:** {lowest_subject}\n\n"
            f"Average Exam Score: {lowest_score:.2f}"
        )

    st.info(
        f"Overall average exam score: {overall_average:.2f}"
    )

    st.info(
        f"Overall average attendance: {attendance_average:.2f}%"
    )

else:
    st.warning("No data available for the selected filters.")



# Download Filtered Student Data
st.subheader("Export Student Performance Data")

filtered_csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Student Data (CSV)",
    data=filtered_csv,
    file_name="filtered_student_performance.csv",
    mime="text/csv"
)
