delete from Emp
where DeptNo in (
    select DeptNo
    from Dept
    where Loc = 'Chennai'
);
