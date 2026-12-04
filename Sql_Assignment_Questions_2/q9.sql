use sql_assignment_2;
select monthname(Ordered_Date) as Month_Name
from Orders
group by month(Ordered_Date), monthname(Ordered_Date)
order by count(*) desc
limit 1;
