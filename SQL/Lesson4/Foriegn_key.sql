-- FOREIGN KEY
-- Foreign key is used to connect two tables.

CREATE TABLE courses(
    id INT PRIMARY KEY,
        course TEXT
        );

INSERT INTO courses(id,course)
VALUES
(10,'BCA'),
(20,'BBA');


-- students.course_id references courses.id

CREATE TABLE students_fk(
    id INT PRIMARY KEY,
        name TEXT,
            course_id INT REFERENCES courses(id)
);
        
-- This works because course 10 exists
INSERT INTO students_fk(id,name,course_id)
VALUES(1,'Ayush',10);

-- This works because course 20 exists
INSERT INTO students_fk(id,name,course_id)
VALUES(2,'Rahul',20);

-- NULL is allowed in a foreign key unless NOT NULL is specified
INSERT INTO students_fk(id,name,course_id)
VALUES(3,'Ravi',NULL);

-- This will be rejected because course 99 does not exist
-- INSERT INTO students_fk(id,name,course_id)
-- VALUES(4,'Rani',99);