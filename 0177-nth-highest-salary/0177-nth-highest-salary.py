import pandas as pd

def nth_highest_salary(employee: pd.DataFrame, n: int) -> pd.DataFrame:
    _salary_df = pd.DataFrame()
    
    salary_list = sorted(set(employee['salary']),reverse=True)
    

    if n > 0 and n <= len(salary_list):
        _salary = salary_list[n-1]
    else:
        _salary = None

    _salary_df.loc[0, f'getNthHighestSalary({n})'] = _salary

    return _salary_df