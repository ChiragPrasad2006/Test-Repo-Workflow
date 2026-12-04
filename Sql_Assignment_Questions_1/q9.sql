use sql_assignment_1;
select
    min(Sal) as Minimum_Salary,
    max(Sal) as Maximum_Salary,
    avg(Sal) as Average_Salary
from Emp;
