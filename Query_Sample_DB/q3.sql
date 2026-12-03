use pacewisdom_db;

select
    o.order_id,
    c.first_name as customer_first_name,
    c.last_name as customer_last_name,
    e.first_name as employee_first_name,
    e.last_name as employee_last_name,
    p.product_name,
    oi.quantity,
    oi.unit_price,
    oi.quantity * oi.unit_price as line_total
from orders as o
inner join customers as c
    on o.customer_id = c.customer_id
inner join employees as e
    on o.employee_id = e.employee_id
inner join order_items as oi
    on o.order_id = oi.order_id
inner join products as p
    on oi.product_id = p.product_id;
