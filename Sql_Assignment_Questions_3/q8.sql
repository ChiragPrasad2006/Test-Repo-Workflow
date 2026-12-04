use sql_assignment_3;

select employees.EmployeeID, employees.FirstName
from employees
left join projects on employees.EmployeeID = projects.LeadEmployeeID
where projects.ProjectID is null
order by employees.EmployeeID;
