--COUNT
--COUNT(*) counts all rows
--COUNT(column) counts only non NULL values in that column

CREATE TABLE students_count(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT,
    course TEXT
);

INSERT INTO students_count(name,course)
VALUES
('Ayush Raj','BCA'),
('Arpita','BBA'),
('Rahul','BCA'),
('Ravi','BCA'),
(NULL,'BBA'),
('Vansh','BCA');

--counts all rows
SELECT COUNT(*)
FROM students_count;

--counts only non NULL names
SELECT COUNT(name)
FROM students_count;

--count students in BCA
SELECT COUNT(*)
FROM students_count
WHERE course = 'BCA';

--count different courses
SELECT COUNT(DISTINCT course)
FROM students_count;