--using WHERE in SQL to filter out the non required row
SELECT * FROM students
where id = 103;
--Selecting a single attribute to show 
SELECT * FROM students
where id > 100;
SELECT * FROM students
where id != 100;
-- there are more similar logical operators like: ,<,>=,<=
