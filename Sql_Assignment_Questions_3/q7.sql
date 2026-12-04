use sql_assignment_3;

select projects.ProjectName, employees.FirstName
from projects
join employees on projects.LeadEmployeeID = employees.EmployeeID
order by projects.ProjectID;
