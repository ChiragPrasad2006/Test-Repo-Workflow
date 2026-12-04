use sql_assignment_2;
select Customer_Name
from Customer
where Customer_Id not in (
    select Customer_Id
    from Orders
);
