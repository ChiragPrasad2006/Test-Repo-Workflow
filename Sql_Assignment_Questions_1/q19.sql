create table Emp_Bkp like Emp;

insert into Emp_Bkp
select *
from Emp;
