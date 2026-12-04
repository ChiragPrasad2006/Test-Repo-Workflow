use sql_assignment_2;
select distinct c.Customer_Id, c.Customer_Name
from Customer c
join Orders o on c.Customer_Id = o.Customer_Id
where o.Ordered_Date = (
    select min(Ordered_Date)
    from Orders
)
or o.Ordered_Date = (
    select max(Ordered_Date)
    from Orders
);
