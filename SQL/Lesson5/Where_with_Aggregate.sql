--USING WHERE WITH AGGREGATE FUNCTIONS
--WHERE filters the rows before the aggregate function is applied

CREATE TABLE employees(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT,
    department TEXT,
    salary INT
);

INSERT INTO employees(name,department,salary)
VALUES
('Ayush Raj','IT',50000),
('Rahul','IT',40000),
('Ravi','HR',30000),
('Rani','HR',35000),
('Aman','Sales',45000);

--calculate the average salary of only IT employees
SELECT AVG(salary)
FROM employees
WHERE department = 'IT';

--calculate the total salary of employees whose salary is above 35000
SELECT SUM(salary)
FROM employees
WHERE salary > 35000;