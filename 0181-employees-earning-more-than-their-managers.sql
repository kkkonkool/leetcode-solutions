-- Write your MySQL query statement below
SELECT e.name AS Employee
FROM Employee AS m INNER JOIN Employee AS e
ON e.managerId = m.id
WHERE e.salary > m.salary;