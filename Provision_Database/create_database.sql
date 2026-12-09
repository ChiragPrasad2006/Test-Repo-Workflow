create role limited_user
    login
    noinherit
    nosuperuser
    nocreatedb
    nocreaterole
    noreplication;

\password limited_user

create database pacewisdom_db;

\connect pacewisdom_db

revoke create on schema public from public;

create table customers (
    customer_id integer primary key,
    first_name varchar(50),
    last_name varchar(50),
    city varchar(50)
);

insert into customers (customer_id, first_name, last_name, city) values
(1, 'alice', 'johnson', 'new york'),
(2, 'bob', 'smith', 'chicago'),
(3, 'charlie', 'davis', 'austin');

grant connect on database pacewisdom_db to limited_user;
grant usage on schema public to limited_user;
grant select, insert, update, delete on customers to limited_user;
