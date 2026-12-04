use sql_assignment_1;
select Dept.*
from Dept
inner join Emp
    on Dept.DeptNo = Emp.DeptNo
group by Dept.DeptNo, Dept.Dname, Dept.Loc
having count(Emp.EmpNo) > 1;
