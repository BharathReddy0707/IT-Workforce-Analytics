-- IT Workforce Analytics & Employee Insights
-- Author: Mokshagna Sompalli

-- 1. Create Table
CREATE TABLE IT_Workforce (
    EmployeeID INT PRIMARY KEY,
    Age INT,
    Gender VARCHAR(10),
    Department VARCHAR(50),
    JobRole VARCHAR(50),
    Education VARCHAR(20),
    MonthlyIncome INT,
    YearsAtCompany INT,
    JobSatisfaction INT,
    WorkLifeBalance INT,
    OverTime VARCHAR(5),
    Attrition VARCHAR(5),
    PerformanceRating INT
);

-- 2. Overall Workforce Summary & Attrition Rate
SELECT 
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Total_Attrition,
    ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS Attrition_Rate_Pct,
    ROUND(AVG(MonthlyIncome), 2) AS Avg_Monthly_Income
FROM IT_Workforce;

-- 3. Department-wise Headcount, Avg Salary & Attrition Rate
SELECT 
    Department,
    COUNT(*) AS Headcount,
    ROUND(AVG(MonthlyIncome), 2) AS Avg_Salary,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
    ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS Attrition_Rate_Pct
FROM IT_Workforce
GROUP BY Department
ORDER BY Attrition_Rate_Pct DESC;

-- 4. Impact of OverTime on Employee Attrition
SELECT 
    OverTime,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Left_Company,
    ROUND(100.0 * SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS Attrition_Rate_Pct
FROM IT_Workforce
GROUP BY OverTime;

-- 5. Top 5 Highest Paid Job Roles
SELECT 
    JobRole,
    Department,
    ROUND(AVG(MonthlyIncome), 2) AS Avg_Income
FROM IT_Workforce
GROUP BY JobRole, Department
ORDER BY Avg_Income DESC
LIMIT 5;

-- 6. Average Job Satisfaction & Work-Life Balance by Attrition Status
SELECT 
    Attrition,
    ROUND(AVG(JobSatisfaction), 2) AS Avg_Job_Satisfaction,
    ROUND(AVG(WorkLifeBalance), 2) AS Avg_Work_Life_Balance,
    ROUND(AVG(YearsAtCompany), 2) AS Avg_Tenure_Years
FROM IT_Workforce
GROUP BY Attrition;
