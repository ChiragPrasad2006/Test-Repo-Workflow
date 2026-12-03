use pacewisdom_db;

select
    c.customer_id,
    c.first_name,
    c.last_name,
    sum(oi.quantity * oi.unit_price) as total_spent
from customers as c
inner join orders as o
    on c.customer_id = o.customer_id
inner join order_items as oi
    on o.order_id = oi.order_id
group by c.customer_id, c.first_name, c.last_name
having sum(oi.quantity * oi.unit_price) > 5000;
