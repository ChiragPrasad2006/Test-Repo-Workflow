use pacewisdom_db;

select
    o.order_id,
    o.order_date,
    o.status,
    c.customer_id,
    c.first_name,
    c.last_name
from orders as o
inner join customers as c
    on o.customer_id = c.customer_id
order by o.order_date desc;
