import pandas as pd

def second_highest_salary(employee: pd.DataFrame) -> pd.DataFrame:
    second_highest_salary = pd.DataFrame()
    sec_high_salary = [k for k in employee['salary'] if k < max(employee['salary'])]
    
    if sec_high_salary:
        sec_high_salary = max(sec_high_salary)
    else:
        sec_high_salary = None
    
    second_highest_salary.loc[0, 'SecondHighestSalary'] = sec_high_salary

    return second_highest_salary