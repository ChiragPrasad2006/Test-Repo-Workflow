use sql_assignment_2;
select distinct c.Customer_Name, p.Product_Name
from Customer c
join Orders o on c.Customer_Id = o.Customer_Id
join Order_Details od on o.Order_Id = od.Order_Id
join Product p on od.Product_Id = p.Product_Id
order by c.Customer_Name, p.Product_Name;
