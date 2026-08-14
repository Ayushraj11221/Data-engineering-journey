--Creates a table with id as primary key
CREATE TABLE students_pk(
    id INT PRIMARY KEY,
    name TEXT,
    course TEXT
);
--This will add rows with unique IDs

INSERT INTO students_pk
VALUES (100, 'Ayush', 'BCA');

INSERT INTO students_pk
VALUES (101, 'Rahul', 'BCA');

-- Now deliberatelly adding duplicate values will be rejected

INSERT INTO students_pk
VALUES (100, 'Ravi', 'BCA');
--The above row will be rejected

--NULL values will be rejected as well
INSERT INTO students_pk
VALUES (NULL, 'Ravi', 'BCA');

--we can also turn an existing table's column into a primary key
--but the column must be unique and not null
--ALTER TABLE students
--ADD PRIMARY KEY(id);