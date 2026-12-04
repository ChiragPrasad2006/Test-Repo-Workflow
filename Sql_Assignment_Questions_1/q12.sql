select *
from Emp
where date_add(Hire_Date, interval 2 year) < curdate();
