create database if not exists sql_assignment_1;
use sql_assignment_1;

create table Dept (
    DeptNo int primary key,
    Dname varchar(100),
    Loc varchar(100)
);

create table Emp (
    EmpNo int primary key,
    Ename varchar(100),
    Sal int,
    Hire_Date date,
    Commission int,
    DeptNo int,
    Mgr int,
    foreign key (DeptNo) references Dept(DeptNo)
);

insert into Dept (DeptNo, Dname, Loc) values
(10, 'Accounts', 'Bangalore'),
(20, 'IT', 'Delhi'),
(30, 'Production', 'Chennai'),
(40, 'Sales', 'Hyd'),
(50, 'Admn', 'London');

insert into Emp (EmpNo, Ename, Sal, Hire_Date, Commission, DeptNo, Mgr) values
(1001, 'Sachin', 19000, '1980-01-01', 2100, 20, 1003),
(1002, 'Kapil', 15000, '1970-01-01', 2300, 10, 1003),
(1003, 'Stefen', 12000, '1990-01-01', 500, 20, 1007),
(1004, 'Williams', 9000, '2001-01-01', null, 30, 1007),
(1005, 'John', 5000, '2005-01-01', null, 30, 1006),
(1006, 'Dravid', 19000, '1985-01-01', 2400, 10, 1007),
(1007, 'Martin', 21000, '2000-01-01', 1040, null, null);
