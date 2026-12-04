use sql_assignment_3;

select departments.DeptName, count(employees.EmployeeID) as EmployeeCount
from departments
join employees on departments.DepartmentID = employees.DepartmentID
group by departments.DepartmentID, departments.DeptName
having count(employees.EmployeeID) > 1
order by departments.DepartmentID;
