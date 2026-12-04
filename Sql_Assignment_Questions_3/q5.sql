use sql_assignment_3;

select concat(FirstName, ' ', LastName) as full_name
from employees
where Salary > 65000
and HireDate > '2021-01-01';
