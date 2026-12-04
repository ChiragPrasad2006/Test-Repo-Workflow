use sql_assignment_2;
select *
from Product
where Product_Id not in (
    select Product_Id
    from Order_Details
)
order by Product_Id;
