use pacewisdom_db;

select
    p.product_id,
    p.product_name,
    p.category
from products as p
left join order_items as oi
    on p.product_id = oi.product_id
where oi.product_id is null;
