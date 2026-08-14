--Using LIMIT to LIMIT the number of rows displayed.
SELECT * FROM students
LIMIT 3;
--Using LIMIT + ORDER BY to gain desired order and amount of rows.
SELECT * FROM students
ORDER BY id DESC
LIMIT 4;