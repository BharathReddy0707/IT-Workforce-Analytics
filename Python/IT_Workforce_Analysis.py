# IT Workforce Analytics & Employee Insights
# Author: Mokshagna Sompalli
# Tools: Python (Pandas, Matplotlib)

import pandas as pd
import matplotlib.pyplot as plt

# 1. Load Dataset
df = pd.read_csv('Dataset/IT_Workforce_Employee_Data.csv')

print("--- Dataset Overview ---")
print(df.info())
print("\nFirst 5 Rows:")
print(df.head())

# 2. Data Cleaning & Feature Engineering
print("\nMissing Values Check:")
print(df.isnull().sum())

# Create Attrition_Flag column (1 = Yes, 0 = No)
df['Attrition_Flag'] = df['Attrition'].map({'Yes': 1, 'No': 0})

# 3. Overall Workforce KPIs
total_employees = len(df)
active_employees = (df['Attrition'] == 'No').sum()
total_attrition = df['Attrition_Flag'].sum()
attrition_rate = (total_attrition / total_employees) * 100
avg_salary = df['MonthlyIncome'].mean()

print("\n--- Overall Workforce KPIs ---")
print(f"Total Employees   : {total_employees}")
print(f"Active Employees  : {active_employees}")
print(f"Total Attrition   : {total_attrition}")
print(f"Attrition Rate    : {attrition_rate:.2f}%")
print(f"Avg Monthly Income: ₹{avg_salary:,.2f}")

# 4. Department-Wise Analysis
dept_summary = df.groupby('Department').agg(
    Total_Employees=('EmployeeID', 'count'),
    Total_Attrition=('Attrition_Flag', 'sum'),
    Attrition_Rate_Pct=('Attrition_Flag', lambda x: round(x.mean() * 100, 2)),
    Avg_Monthly_Income=('MonthlyIncome', lambda x: round(x.mean(), 2))
).sort_values(by='Attrition_Rate_Pct', ascending=False)

print("\n--- Department-Wise Summary ---")
print(dept_summary)

# 5. OverTime Impact on Attrition
overtime_summary = df.groupby('OverTime').agg(
    Total_Employees=('EmployeeID', 'count'),
    Left_Company=('Attrition_Flag', 'sum'),
    Attrition_Rate_Pct=('Attrition_Flag', lambda x: round(x.mean() * 100, 2))
)

print("\n--- Impact of OverTime on Attrition ---")
print(overtime_summary)

# 6. Top 5 Highest Paid Job Roles
top_roles = df.groupby('JobRole')['MonthlyIncome'].mean().sort_values(ascending=False).head(5)
print("\n--- Top 5 Highest Paid Job Roles ---")
print(top_roles)

# 7. Visualizations
plt.figure(figsize=(10, 5))
dept_summary['Attrition_Rate_Pct'].plot(kind='bar', color='#1F4E78', edgecolor='black')
plt.title('Attrition Rate (%) by Department', fontsize=14, fontweight='bold')
plt.xlabel('Department', fontsize=12)
plt.ylabel('Attrition Rate (%)', fontsize=12)
plt.xticks(rotation=30)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('Screenshots/department_attrition_rate.png')
print("\nSaved chart: Screenshots/department_attrition_rate.png")

plt.figure(figsize=(10, 5))
dept_summary['Avg_Monthly_Income'].sort_values().plot(kind='barh', color='#2E75B6', edgecolor='black')
plt.title('Average Monthly Income (₹) by Department', fontsize=14, fontweight='bold')
plt.xlabel('Average Monthly Income (₹)', fontsize=12)
plt.ylabel('Department', fontsize=12)
plt.grid(axis='x', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('Screenshots/department_avg_salary.png')
print("Saved chart: Screenshots/department_avg_salary.png")
