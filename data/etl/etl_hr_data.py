import pandas as pd
import duckdb

con = duckdb.connect("warehouse/hr_analytics.duckdb")

employee = pd.read_csv('./data/raw/general_data.csv')
manager_survey = pd.read_csv('./data/raw/manager_survey_data.csv')
employee_survey = pd.read_csv('./data/raw/employee_survey_data.csv')

print(employee.head(2))
print(manager_survey.head(2))
print(employee_survey.head(2))