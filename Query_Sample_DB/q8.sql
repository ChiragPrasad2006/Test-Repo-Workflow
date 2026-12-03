use pacewisdom_db;

delimiter //

create procedure place_order(
    in p_customer_id int,
    in p_employee_id int,
    in p_product_id int
)
begin
    declare v_order_id int;
    declare v_unit_price decimal(10,2);

    declare exit handler for sqlexception
    begin
        rollback;
        resignal;
    end;

    start transaction;

    update products
    set stock_qty = stock_qty - 2
    where product_id = p_product_id
      and stock_qty >= 2;

    if row_count() = 0 then
        signal sqlstate '45000'
            set message_text = 'Product not found or insufficient stock';
    end if;

    select unit_price
    into v_unit_price
    from products
    where product_id = p_product_id;

    insert into orders (customer_id, employee_id, order_date, status)
    values (p_customer_id, p_employee_id, current_date, 'Placed');

    set v_order_id = last_insert_id();

    insert into order_items (order_id, product_id, quantity, unit_price)
    values (v_order_id, p_product_id, 2, v_unit_price);

    commit;
end //

delimiter ;

-- Call with existing customer, employee, and product IDs:
-- call place_order(1, 1, 1);
