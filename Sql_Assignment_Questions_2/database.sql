create database if not exists sql_assignment_2;
use sql_assignment_2;

create table Customer (
    Customer_Id int primary key,
    Customer_Name varchar(100)
);

create table Product (
    Product_Id int primary key,
    Product_Name varchar(100),
    Product_Price int
);

create table Orders (
    Order_Id int primary key,
    Customer_Id int,
    Ordered_Date date,
    foreign key (Customer_Id) references Customer(Customer_Id)
);

create table Order_Details (
    Order_Detail_Id int primary key,
    Order_Id int,
    Product_Id int,
    Quantity int,
    foreign key (Order_Id) references Orders(Order_Id),
    foreign key (Product_Id) references Product(Product_Id)
);

insert into Customer (Customer_Id, Customer_Name) values
(1, 'John'),
(2, 'Smith'),
(3, 'Ricky'),
(4, 'Walsh'),
(5, 'Stefen'),
(6, 'Fleming'),
(7, 'Thomson'),
(8, 'David');

insert into Product (Product_Id, Product_Name, Product_Price) values
(1, 'Television', 19000),
(2, 'DVD', 3600),
(3, 'Washing Machine', 7600),
(4, 'Computer', 35900),
(5, 'Ipod', 3210),
(6, 'Panasonic Phone', 2100),
(7, 'Chair', 360),
(8, 'Table', 490),
(9, 'Sound System', 12050),
(10, 'Home Theatre', 19350);

insert into Orders (Order_Id, Customer_Id, Ordered_Date) values
(1, 4, '2005-01-10'),
(2, 2, '2006-02-10'),
(3, 3, '2005-03-20'),
(4, 3, '2006-03-10'),
(5, 1, '2007-04-05'),
(6, 7, '2006-12-13'),
(7, 6, '2008-03-13'),
(8, 6, '2004-11-29'),
(9, 5, '2005-01-13'),
(10, 1, '2007-12-12');

insert into Order_Details (Order_Detail_Id, Order_Id, Product_Id, Quantity) values
(1, 1, 3, 1),
(2, 1, 2, 3),
(3, 2, 10, 2),
(4, 3, 7, 10),
(5, 3, 4, 2),
(6, 3, 5, 4),
(7, 4, 3, 1),
(8, 5, 1, 2),
(9, 5, 2, 1),
(10, 6, 5, 1),
(11, 7, 6, 1),
(12, 8, 10, 2),
(13, 8, 3, 1),
(14, 9, 10, 3),
(15, 10, 1, 1);
