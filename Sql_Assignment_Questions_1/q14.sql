use sql_assignment_1;
select
    Dept.Dname,
    sum(Emp.Sal) as Total_Salary
from Dept
inner join Emp
    on Dept.DeptNo = Emp.DeptNo
group by Dept.DeptNo, Dept.Dname;
