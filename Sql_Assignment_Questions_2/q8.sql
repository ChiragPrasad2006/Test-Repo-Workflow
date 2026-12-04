use sql_assignment_2;
select Customer_Id, Customer_Name
from Customer
where Customer_Id in (
    select Customer_Id
    from Orders
    group by Customer_Id, year(Ordered_Date)
    having count(*) > 1
)
order by Customer_Id;
