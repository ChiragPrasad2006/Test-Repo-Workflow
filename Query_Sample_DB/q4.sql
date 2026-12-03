use pacewisdom_db;

select
    c.customer_id,
    c.first_name,
    c.last_name,
    coalesce(sum(oi.quantity * oi.unit_price), 0) as total_spent,
    count(distinct o.order_id) as order_count
from customers as c
left join orders as o
    on c.customer_id = o.customer_id
left join order_items as oi
    on o.order_id = oi.order_id
group by c.customer_id, c.first_name, c.last_name
order by total_spent desc;
