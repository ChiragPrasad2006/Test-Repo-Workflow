use sql_assignment_1;
select
    employee.Ename as Employee_Name,
    manager.Ename as Manager_Name
from Emp as employee
left join Emp as manager
    on employee.Mgr = manager.EmpNo;
