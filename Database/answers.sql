--QUESTION 1
CREATE DATABASE salesDB;
-- QUESTION 2
DROP DATABASE demo;
-- week 2
-- 1. Retrieve checkNumber, paymentDate, and amount from payments table
SELECT checkNumber, paymentDate, amount
FROM payments;

-- 2. Retrieve orders that are 'In Process' and sort by orderDate (descending)
SELECT orderDate, requiredDate, status
FROM orders
WHERE status = 'In Process'
ORDER BY orderDate DESC;

-- 3. Employees whose job title is 'Sales Rep', sorted by employeeNumber (descending)
SELECT firstName, lastName, email
FROM employees
WHERE jobTitle = 'Sales Rep'
ORDER BY employeeNumber DESC;

-- 4. Retrieve all columns and records from offices table
SELECT *
FROM offices;

-- 5. Fetch productName and quantityInStock, sort by buyPrice (ascending), limit to 5
SELECT TOP 5 productName, quantityInStock
FROM products
ORDER BY buyPrice ASC;