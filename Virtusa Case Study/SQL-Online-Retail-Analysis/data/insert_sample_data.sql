USE online_retail;

INSERT INTO Customers VALUES
(1, 'Ravi', 'Hyderabad'),
(2, 'Sneha', 'Mumbai'),
(3, 'Arjun', 'Delhi'),
(4, 'Meena', 'Chennai');

INSERT INTO Products VALUES
(101, 'Laptop', 'Electronics', 50000),
(102, 'Headphones', 'Electronics', 2000),
(103, 'Shoes', 'Fashion', 3000),
(104, 'Book', 'Education', 500);

INSERT INTO Orders VALUES
(1001, 1, '2026-01-10'),
(1002, 2, '2026-01-15'),
(1003, 1, '2026-02-05'),
(1004, 3, '2026-02-20');

INSERT INTO Order_Items VALUES
(1001, 101, 1),
(1001, 104, 2),
(1002, 102, 2),
(1003, 103, 1),
(1004, 101, 1),
(1004, 102, 1);
