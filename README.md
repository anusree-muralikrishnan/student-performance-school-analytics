
# Student Performance & School Analytics Dashboard


## Live Dashboard

[Click here to view the Student Performance & School Analytics Dashboard](https://student-performance-school-analytics.streamlit.app/)

## Dashboard Preview

### 1. Dashboard Overview

![Dashboard Overview](screenshots/dashboard-overview.png)

### 2. Subject-wise Analytics

![Subject-wise Analytics](screenshots/analytics-charts.png)

## Project Overview



## Project Overview

The Student Performance & School Analytics Dashboard is an interactive data analytics application developed using Python and Streamlit.

The project analyzes student academic performance, attendance patterns and subject-wise results to help identify performance trends and students who may require academic support.

## Objectives

- Analyze student academic performance.
- Monitor attendance patterns.
- Compare examination scores across subjects and classes.
- Identify students requiring academic support.
- Generate data-driven academic insights.

## Key Features

- Interactive dashboard with KPI cards.
- Class and subject filters.
- Subject-wise average examination score analysis.
- Student attendance distribution histogram.
- Attendance vs examination score scatter plot.
- Student performance category analysis.
- Academic support identification.
- Automated performance insights.
- Downloadable CSV reports.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis |
| Pandas | Data cleaning and manipulation |
| Plotly | Interactive visualizations |
| Streamlit | Dashboard development |
| SQLite | Database management |
| SQL | Data querying |

## Project Structure

```text
Student Performance & School Analytics Dashboard/
│
├── app.py
├── requirements.txt
├── data/
│   ├── student_performance.csv
│   ├── cleaned_student_performance.csv
│   └── school_analytics.db
│
├── src/
│   ├── generate_data.py
│   ├── data_analysis.py
│   ├── database_setup.py
│   ├── sql_analysis.py
│   └── visualizations.py
│
├── assets/
├── notebooks/
└── README.md
```

## Installation and Setup

1. Clone the repository.

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project folder.

```bash
cd "Student Performance & School Analytics Dashboard"
```

3. Create a virtual environment.

```bash
python -m venv venv
```

4. Activate the environment.

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

5. Install dependencies.

```bash
pip install -r requirements.txt
```

6. Run the dashboard.

```bash
streamlit run app.py
```

## Academic Support Criteria

The dashboard flags student-subject records when:

- Examination score is below 50.
- Attendance percentage is below 75%.

These are project-defined monitoring thresholds.

## Dataset

The project uses a dataset containing 500 student-subject records with information such as:

- Student ID
- Class
- Gender
- Subject
- Attendance percentage
- Study hours per day
- Assignment score
- Examination score

The dataset is intended for demonstration and academic analysis.

## Future Enhancements

- Predictive student performance analysis using Machine Learning.
- Advanced school-level comparative analytics.
- Automated academic performance reports.
- Integration with real-world educational datasets.

## Author

Anusree Muralikrishnan
BCA 
VIT Vellore
