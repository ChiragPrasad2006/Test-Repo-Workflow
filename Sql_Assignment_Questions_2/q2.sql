use sql_assignment_2;
select o.Order_Id, o.Ordered_Date, sum(p.Product_Price * od.Quantity) as Total_Price
from Orders o
join Order_Details od on o.Order_Id = od.Order_Id
join Product p on od.Product_Id = p.Product_Id
group by o.Order_Id, o.Ordered_Date
order by o.Order_Id;
