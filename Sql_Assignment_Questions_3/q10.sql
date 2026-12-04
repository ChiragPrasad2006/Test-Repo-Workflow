use sql_assignment_3;

select concat(FirstName, ' ', LastName) as full_name, Salary as salary
from employees
where Salary = (select max(Salary) from employees);
