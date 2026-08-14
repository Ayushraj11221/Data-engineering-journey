--Create a table with automatic sequencing by IDENTITY
CREATE TABLE auto_students(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT,
    course TEXT
);
--ID sequence will be automatically generated uniquely
INSERT INTO auto_students(name,course)
VALUES('Ayush Raj','BCA');

INSERT INTO auto_students(name,course)
VALUES('R.Rajkumar','BCA');
--WE can set increment steps number as well and even the starting sequence
--ALTER TABLE auto_students
--ALTER COLUMN id
--RESTART WITH 9
--SET INCREMENT BY 2