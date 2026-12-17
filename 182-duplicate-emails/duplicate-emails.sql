-- SELECT email
-- FROM person
-- GROUP BY email
-- HAVING COUNT(*) > 1;


SELECT email
FROM Person
GROUP BY email
HAVING COUNT(*) > 1;