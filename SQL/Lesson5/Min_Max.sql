--MIN AND MAX
--MIN gives the smallest value
--MAX gives the largest value

CREATE TABLE student_marks_min_max(
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name TEXT,
    marks INT
);

INSERT INTO student_marks_min_max(name,marks)
VALUES
('Ayush Raj',85),
('Arpita',72),
('Amethi Kumari',91),
('Abdul Ali',78),
('Samay rajput',88);

--find the lowest marks
SELECT MIN(marks)
FROM student_marks_min_max;

--find the highest marks
SELECT MAX(marks)
FROM student_marks_min_max;