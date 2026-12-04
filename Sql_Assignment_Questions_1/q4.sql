select
    Ename,
    Sal + ifnull(Commission, 0) as Gross_Salary
from Emp;
