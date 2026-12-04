create database if not exists sql_assignment_3;
use sql_assignment_3;

create table departments (
    DepartmentID int primary key,
    DeptName varchar(100),
    Location varchar(100)
);

create table employees (
    EmployeeID int primary key,
    FirstName varchar(100),
    LastName varchar(100),
    DepartmentID int,
    HireDate date,
    Salary decimal(10, 2),
    foreign key (DepartmentID) references departments(DepartmentID)
);

create table projects (
    ProjectID int primary key,
    ProjectName varchar(100),
    LeadEmployeeID int,
    Budget decimal(10, 2),
    Status varchar(20),
    foreign key (LeadEmployeeID) references employees(EmployeeID)
);

insert into departments (DepartmentID, DeptName, Location) values
(1, 'Engineering', 'New York'),
(2, 'Marketing', 'Chicago'),
(3, 'Executive', 'San Francisco'),
(4, 'Sales', 'Austin');

insert into employees (EmployeeID, FirstName, LastName, DepartmentID, HireDate, Salary) values
(101, 'Alice', 'Johnson', 1, '2022-01-15', 75000),
(102, 'Bob', 'Smith', 2, '2021-06-20', 62000),
(103, 'Charlie', 'Davis', 1, '2023-03-10', 58000),
(104, 'Diana', 'Prince', 3, '2020-11-05', 90000),
(105, 'Ethan', 'Hunt', 2, '2022-08-25', 64000);

insert into projects (ProjectID, ProjectName, LeadEmployeeID, Budget, Status) values
(501, 'Alpha Tech', 101, 150000, 'Active'),
(502, 'Beta Cloud', 104, 300000, 'Active'),
(503, 'Gamma SEO', 102, 50000, 'Completed'),
(504, 'Delta Mobile', 101, 80000, 'Pending');
