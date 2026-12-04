use sql_assignment_2;
select Product_Name, Product_Price
from Product
where Product_Id in (
    select Product_Id
    from Order_Details
)
order by Product_Price desc
limit 1;
