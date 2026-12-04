use sql_assignment_3;

select DepartmentID, avg(Salary) as avg_salary
from employees
group by DepartmentID
order by DepartmentID;
