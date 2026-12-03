use pacewisdom_db;

select
    customer_totals.customer_id,
    customer_totals.first_name,
    customer_totals.last_name,
    customer_totals.total_spent
from (
    select
        c.customer_id,
        c.first_name,
        c.last_name,
        coalesce(sum(oi.quantity * oi.unit_price), 0) as total_spent
    from customers as c
    left join orders as o
        on c.customer_id = o.customer_id
    left join order_items as oi
        on o.order_id = oi.order_id
    group by c.customer_id, c.first_name, c.last_name
) as customer_totals
where customer_totals.total_spent > (
    select avg(all_customer_totals.total_spent)
    from (
        select
            c.customer_id,
            coalesce(sum(oi.quantity * oi.unit_price), 0) as total_spent
        from customers as c
        left join orders as o
            on c.customer_id = o.customer_id
        left join order_items as oi
            on o.order_id = oi.order_id
        group by c.customer_id
    ) as all_customer_totals
);
