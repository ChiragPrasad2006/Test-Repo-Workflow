use sql_assignment_2;
select c.Customer_Name, sum(p.Product_Price * od.Quantity) as Total_Amount
from Customer c
join Orders o on c.Customer_Id = o.Customer_Id
join Order_Details od on o.Order_Id = od.Order_Id
join Product p on od.Product_Id = p.Product_Id
group by c.Customer_Id, c.Customer_Name
order by c.Customer_Name;
