CREATE TABLE IF NOT EXISTS students6
(
    student_id INT PRIMARY KEY,
    name TEXT
);
INSERT INTO students6
VALUES(1,'Ayush'),
(2,'Ayesha'),
(3,'Ravi'),
(4,'Modi ji')
ON CONFLICT(student_id) DO NOTHING;

CREATE TABLE IF NOT EXISTS courses6
(
    course_id INT PRIMARY KEY,
    course_name TEXT,
    fee INT
);
INSERT INTO courses6 
VALUES (101,'BCA',45000),
(102,'BBA',13500),
(103,'MCA',60000)
ON CONFLICT(course_id) DO NOTHING;

CREATE TABLE IF NOT EXISTS s6_enrollments
(
    enrollment_id INT PRIMARY KEY,
    student_id INT REFERENCES students6(student_id),
    course_id INT REFERENCES courses6(course_id),
    status TEXT
);
INSERT INTO s6_enrollments
VALUES(12701,1,101,'ACTIVE'),
(12702,2,101,'ACTIVE'),
(12703,1,102,'DROPPED'),
(12704,3,102,'ACTIVE'),
(12705,4,103,'DROPPED')
ON CONFLICT(enrollment_id) DO NOTHING;

SELECT c.course_name,s.name,s.student_id,e.status FROM courses6 c 
LEFT JOIN s6_enrollments e ON c.course_id = e.course_id
LEFT JOIN students6 s ON e.student_id = s.student_id
WHERE status = 'ACTIVE';