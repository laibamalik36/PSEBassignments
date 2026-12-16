-- Create a simple employees table
CREATE TABLE employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    salary INTEGER
);

-- Add sample records
INSERT INTO employees (id, name, department, salary)
VALUES
(1, 'Ali', 'IT', 50000),
(2, 'Sara', 'HR', 45000),
(3, 'Ahmed', 'IT', 55000);

-- SELECT: show all records
SELECT * FROM employees;

-- WHERE: show employees from IT department
SELECT * FROM employees
WHERE department = 'IT';

-- UPDATE: change Sara's salary
UPDATE employees
SET salary = 48000
WHERE id = 2;

-- Check the updated record
SELECT * FROM employees
WHERE id = 2;

-- DELETE: remove Ahmed's record
DELETE FROM employees
WHERE id = 3;

-- Check remaining records
SELECT * FROM employees;
