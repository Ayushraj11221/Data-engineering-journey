--HAVING
--HAVING is used to filter groups
--WHERE filters individual rows
--HAVING filters groups after GROUP BY

CREATE TABLE employees_having(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT,
    department TEXT,
    salary INT
);

INSERT INTO employees_having(name,department,salary)
VALUES
('Ayush Raj','IT',50000),
('Rahul','IT',40000),
('Ravi','HR',30000),
('Rani','HR',35000),
('Aman','Sales',45000);

--show only departments whose average salary is greater than 40000
SELECT department, AVG(salary)
FROM employees_having
GROUP BY department
HAVING AVG(salary) > 40000;

--show only departments having more than one employee
SELECT department, COUNT(*)
FROM employees_having
GROUP BY department
HAVING COUNT(*) > 1;