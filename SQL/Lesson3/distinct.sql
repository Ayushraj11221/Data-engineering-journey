--DISTINCT retuns non duplicate rows as you add more coulumns each element
--difference in the row can make it unique in DISTINCT we can also use ORDER BY 
--and LIMIT with it as well to make the database look cleaner and reduce 
--redundancy
SELECT DISTINCT id,name
FROM students
ORDER BY id ASC;
