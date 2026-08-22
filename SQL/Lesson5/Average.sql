--AVG
--AVG is used to calculate the average of a numeric column

CREATE TABLE student_marks(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT,
    course TEXT,
    marks INT
);

INSERT INTO student_marks(name,course,marks)
VALUES
('Ayush Raj','BCA',85),
('Arpita','BBA',72),
('Amethi Kumari','B.tech',91),
('Abdul Ali','B.tech',78),
('Samay rajput','MCA',88);

--calculate the average marks
SELECT AVG(marks)
FROM student_marks;