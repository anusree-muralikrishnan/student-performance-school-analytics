
-- Class-wise performance
SELECT Class, AVG(Exam_Score)
FROM student_performance
GROUP BY Class;

-- Subject-wise performance
SELECT Subject, AVG(Exam_Score)
FROM student_performance
GROUP BY Subject;

-- Top-performing students
SELECT Student_ID, Exam_Score
FROM student_performance
ORDER BY Exam_Score DESC
LIMIT 10;

-- Students requiring support
SELECT Student_ID, Attendance_Percentage, Exam_Score
FROM student_performance
WHERE Attendance_Percentage < 75
AND Exam_Score < 40;
