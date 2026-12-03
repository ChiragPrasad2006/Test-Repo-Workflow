create database if not exists pacewisdom_db;
use pacewisdom_db;

create table customers (
    customer_id int primary key,
    first_name varchar(50),
    last_name varchar(50),
    email varchar(100),
    city varchar(50),
    signup_date date
);

create table employees (
    employee_id int primary key,
    first_name varchar(50),
    last_name varchar(50),
    department varchar(50),
    hire_date date
);

create table products (
    product_id int primary key,
    product_name varchar(100),
    category varchar(50),
    unit_price decimal(10,2),
    stock_qty int
);

create table orders (
    order_id int primary key,
    customer_id int,
    employee_id int,
    order_date date,
    status varchar(20),
    foreign key (customer_id) references customers(customer_id),
    foreign key (employee_id) references employees(employee_id)
);

create table order_items (
    order_item_id int primary key,
    order_id int,
    product_id int,
    quantity int,
    unit_price decimal(10,2),
    foreign key (order_id) references orders(order_id),
    foreign key (product_id) references products(product_id)
);
