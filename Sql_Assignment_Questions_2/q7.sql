use sql_assignment_2;
select c.Customer_Id, c.Customer_Name
from Customer c
join Orders o on c.Customer_Id = o.Customer_Id
group by c.Customer_Id, c.Customer_Name
having count(o.Order_Id) = (
    select count(*)
    from Orders
    group by Customer_Id
    order by count(*) desc
    limit 1
)
order by c.Customer_Id;
