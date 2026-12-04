
import sqlite3
import pandas as pd
import os

# Locate project folder
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Database location
db_path = os.path.join(
    BASE_DIR,
    "data",
    "school_analytics.db"
)

# Connect to database
connection = sqlite3.connect(db_path)

print("\n========== SQL SCHOOL ANALYTICS ==========")

# QUERY 1: Display first five students
print("\n1. FIRST FIVE STUDENTS")

query1 = """
SELECT *
FROM student_performance
LIMIT 5
"""

print(pd.read_sql_query(query1, connection))


# QUERY 2: Count total students
print("\n2. TOTAL STUDENTS")

query2 = """
SELECT COUNT(DISTINCT Student_ID) AS Total_Students
FROM student_performance
"""

print(pd.read_sql_query(query2, connection))


# QUERY 3: Average examination score
print("\n3. AVERAGE EXAM SCORE")

query3 = """
SELECT ROUND(AVG(Exam_Score), 2) AS Average_Score
FROM student_performance
"""

print(pd.read_sql_query(query3, connection))


# QUERY 4: Top 10 students
print("\n4. TOP 10 STUDENTS")

query4 = """
SELECT Student_ID, Class, Subject, Exam_Score
FROM student_performance
ORDER BY Exam_Score DESC
LIMIT 10
"""

print(pd.read_sql_query(query4, connection))


# QUERY 5: Students with low attendance
print("\n5. STUDENTS WITH LOW ATTENDANCE")

query5 = """
SELECT Student_ID, Class, Attendance_Percentage
FROM student_performance
WHERE Attendance_Percentage < 75
ORDER BY Attendance_Percentage ASC
"""

print(pd.read_sql_query(query5, connection))


print("\n6. CLASS-WISE PERFORMANCE")

query6 = """
SELECT
    Class,
    ROUND(AVG(Exam_Score), 2) AS Average_Score,
    COUNT(*) AS Total_Records
FROM student_performance
GROUP BY Class
ORDER BY Average_Score DESC
"""

print(pd.read_sql_query(query6, connection))



print("\n7. SUBJECT-WISE PERFORMANCE")

query7 = """
SELECT
    Subject,
    ROUND(AVG(Exam_Score), 2) AS Average_Score,
    MAX(Exam_Score) AS Highest_Score,
    MIN(Exam_Score) AS Lowest_Score
FROM student_performance
GROUP BY Subject
ORDER BY Average_Score DESC
"""

print(pd.read_sql_query(query7, connection))



print("\n8. STUDENTS REQUIRING SUPPORT")

query8 = """
SELECT
    Student_ID,
    Class,
    Attendance_Percentage,
    Exam_Score
FROM student_performance
WHERE Attendance_Percentage < 75
AND Exam_Score < 40
ORDER BY Exam_Score ASC
"""

print(pd.read_sql_query(query8, connection))



print("\n9. PERFORMANCE CATEGORIES")

query9 = """
SELECT
    CASE
        WHEN Exam_Score >= 85 THEN 'Excellent'
        WHEN Exam_Score >= 70 THEN 'Good'
        WHEN Exam_Score >= 50 THEN 'Average'
        ELSE 'Needs Improvement'
    END AS Performance_Category,
    COUNT(*) AS Number_Of_Students
FROM student_performance
GROUP BY Performance_Category
ORDER BY Number_Of_Students DESC
"""

print(pd.read_sql_query(query9, connection))



print("\n10. CLASSES REQUIRING ATTENTION")

query10 = """
SELECT
    Class,
    ROUND(AVG(Exam_Score), 2) AS Average_Score
FROM student_performance
GROUP BY Class
HAVING AVG(Exam_Score) < 70
ORDER BY Average_Score ASC
"""

print(pd.read_sql_query(query10, connection))






connection.close()

print("\nSQL ANALYSIS COMPLETED!")
