--SUM
--SUM is used to calculate the total of a numeric column

CREATE TABLE student_fees(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT,
    course TEXT,
    fees INT
);

INSERT INTO student_fees(name,course,fees)
VALUES
('Ayush Raj','BCA',50000),
('Arpita','BBA',45000),
('Amethi Kumari','B.tech',70000),
('Abdul Ali','B.tech',65000),
('Samay rajput','MCA',60000);

--calculate the total fees of all students
SELECT SUM(fees)
FROM student_fees;