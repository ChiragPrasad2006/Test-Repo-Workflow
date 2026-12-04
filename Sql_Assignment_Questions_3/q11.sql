use sql_assignment_3;

select sum(projects.Budget) as Total_budget, employees.DepartmentID
from employees
join departments on employees.DepartmentID = departments.DepartmentID
join projects on employees.EmployeeID = projects.LeadEmployeeID
where departments.DeptName = 'Engineering'
group by employees.DepartmentID;
