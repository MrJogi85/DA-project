import mysql.connector



mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="193720@Ak",
    database="project"
)

cursor = mydb.cursor()
print("\nConnected:", mydb.is_connected())


def run_query(title, query):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)

    cursor.execute(query)
    rows = cursor.fetchall()

   
    for row in rows:
        print(row)
    
    print("Total rows:", len(rows))


query1 = """
SELECT 
    Employee_ID,
    Employee_Name,
    COUNT(*) AS absence_days
FROM employee_attendance
WHERE Status = 'Absent'
GROUP BY Employee_ID, Employee_Name
HAVING COUNT(*) >= 5
ORDER BY absence_days DESC;
"""

run_query("1. Employees with frequent absences", query1)


query2 = """
SELECT 
    Employee_ID,
    Employee_Name,
    AVG(Hours_Worked) AS avg_hours_worked
FROM employee_attendance
GROUP BY Employee_ID, Employee_Name
ORDER BY avg_hours_worked DESC;
"""

run_query("2. Average hours worked per employee", query2)


query3 = """
SELECT 
    Department,
    SUM(CASE WHEN Status = 'Absent' THEN 1 ELSE 0 END) AS total_absent_days,
    COUNT(*) AS total_records,
    ROUND(
        100.0 * SUM(CASE WHEN Status = 'Absent' THEN 1 ELSE 0 END) / COUNT(*),
        2
    ) AS absenteeism_rate_pct
FROM employee_attendance
GROUP BY Department
ORDER BY absenteeism_rate_pct DESC;
"""

run_query("3. Departments with highest absenteeism rate", query3)


query4 = """
SELECT
    DAYNAME(Date) AS weekday,
    SUM(CASE WHEN Status = 'Present' THEN 1 ELSE 0 END) AS present_days,
    SUM(CASE WHEN Status = 'Absent' THEN 1 ELSE 0 END) AS absent_days
FROM employee_attendance
GROUP BY weekday
ORDER BY FIELD(weekday, 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday');
"""

run_query("4. Attendance trends by weekday", query4)


query5 = """
SELECT
    Employee_ID,
    Employee_Name,
    MIN(OverUnder) AS min_status,
    MAX(OverUnder) AS max_status
FROM employee_attendance
GROUP BY Employee_ID, Employee_Name
HAVING 
    MIN(OverUnder) = MAX(OverUnder)
    AND MIN(OverUnder) IN ('Overtime', 'Undertime');
"""

run_query("5. Employees with consistent overtime/undertime", query5)


query6 = """
SELECT
    Job_Role,
    AVG(Productivity_Score) AS avg_productivity
FROM employee_attendance
GROUP BY Job_Role
ORDER BY avg_productivity DESC;
"""

run_query("6. Average productivity by job role", query6)


query7 = """
SELECT 
    Employee_ID,
    Employee_Name
FROM employee_attendance
GROUP BY Employee_ID, Employee_Name
HAVING SUM(CASE WHEN Status = 'Absent' THEN 1 ELSE 0 END) = 0;
"""

run_query("7. Employees with perfect attendance", query7)





