select
    Emp.*,
    Dept.Dname,
    Dept.Loc
from Dept
left join Emp
    on Dept.DeptNo = Emp.DeptNo;
