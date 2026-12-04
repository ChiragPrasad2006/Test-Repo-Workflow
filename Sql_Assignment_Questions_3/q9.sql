use sql_assignment_3;

select departments.DepartmentID, departments.DeptName
from departments
left join employees on departments.DepartmentID = employees.DepartmentID
where employees.EmployeeID is null
order by departments.DepartmentID;
