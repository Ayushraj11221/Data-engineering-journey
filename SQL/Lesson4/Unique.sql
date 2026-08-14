CREATE TABLE students_unique(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT UNIQUE,
    course TEXT
);
INSERT INTO students_unique(name,course)
VALUES
('Ayush Raj','BCA'),
('Arpita','BBA'),
('Amethi Kumari','B.tech'),
('Abdul Ali','B.tech'),
('Samay rajput','MCA'),
('Ravi Raina','MBA');

--this line will be rejected as this name is used and is not unique
INSERT INTO students_unique(name,course)
VALUES('Ayush Raj','B.com')