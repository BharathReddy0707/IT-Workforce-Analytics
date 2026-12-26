# Power BI Dashboard Guide – IT Workforce Analytics

## 1. Data Source
- Import `Dataset/IT_Workforce_Employee_Data.csv` into Power BI Desktop.

## 2. Key DAX Measures
```dax
Total Employees = COUNTROWS(IT_Workforce_Employee_Data)

Total Attrition = 
CALCULATE(
    COUNTROWS(IT_Workforce_Employee_Data),
    IT_Workforce_Employee_Data[Attrition] = "Yes"
)

Active Employees = [Total Employees] - [Total Attrition]

Attrition Rate % = DIVIDE([Total Attrition], [Total Employees], 0)

Avg Monthly Income = AVERAGE(IT_Workforce_Employee_Data[MonthlyIncome])
