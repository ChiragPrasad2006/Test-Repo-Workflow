select
    Dept.Loc,
    count(Emp.EmpNo) as Employee_Count
from Dept
left join Emp
    on Dept.DeptNo = Emp.DeptNo
group by Dept.Loc
order by Dept.Loc;
