--NOT NULL 
CREATE TABLE students_not_null(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT ,
    course TEXT NOT NULL
);
INSERT INTO students_not_null(name,course)
VALUES
('Ayush Raj','BCA');

--this line will be rejected as course cannot be NULL
INSERT INTO students_not_null(name,course)
VALUES('Ayush Raj',NULL)

--DEFAULT

CREATE TABLE bca_students(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT ,
    course TEXT DEFAULT 'BCA'
);
INSERT INTO bca_students(name,course)
VALUES
('Ayush Raj','BCA'),
('Ravina roy','BBA');

--In this row the course will be defaulted to BCA
INSERT INTO bca_students(name)
VALUES('Rahul');

--Check
CREATE TABLE student_details(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT ,
    course TEXT,
    age INT CHECK (age >= 18)
);
INSERT INTO student_details(name,course,age)
VALUES
('Ayush Raj','BCA',18),
('Ravina roy','BBA',22);

--This row will be rejected as it doesnt satisfy the check condition
--on age
INSERT INTO student_details(name,course,age)
VALUES('Rahul','B.tech',15);