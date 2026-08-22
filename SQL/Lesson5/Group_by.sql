--GROUP BY
--GROUP BY is used to make groups based on a column
--aggregate functions can then work on each group

CREATE TABLE employees_group(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT,
    department TEXT,
    salary INT
);

INSERT INTO employees_group(name,department,salary)
VALUES
('Ayush Raj','IT',50000),
('Rahul','IT',40000),
('Ravi','HR',30000),
('Rani','HR',35000),
('Aman','Sales',45000);

--count employees in each department
SELECT department, COUNT(*)
FROM employees_group
GROUP BY department;

--calculate total salary of each department
SELECT department, SUM(salary)
FROM employees_group
GROUP BY department;

--calculate average salary of each department
SELECT department, AVG(salary)
FROM employees_group
GROUP BY department;