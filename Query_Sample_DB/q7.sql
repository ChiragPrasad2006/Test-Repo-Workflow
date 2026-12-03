use pacewisdom_db;

select
    p.product_id,
    p.product_name,
    p.category,
    coalesce(sum(oi.quantity), 0) as units_sold
from products as p
left join order_items as oi
    on p.product_id = oi.product_id
group by p.product_id, p.product_name, p.category
having coalesce(sum(oi.quantity), 0) >= all (
    select coalesce(sum(oi2.quantity), 0)
    from products as p2
    left join order_items as oi2
        on p2.product_id = oi2.product_id
    where p2.category = p.category
    group by p2.product_id
);
