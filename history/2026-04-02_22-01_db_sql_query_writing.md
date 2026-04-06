# Question: SQL query writing
**Paper**: P3
**Module**: Databases
**Topic ID**: db_sql_query_writing
**Date**: 2026-04-02 22:01
**Score**: 0.95

## Question
Given tables:
  Student(sid, name, year)
  Enrols(sid, cid, grade)
  Course(cid, title, lecturer)

Write a single SQL query to find the names of students who are enrolled in ALL courses taught by lecturer 'Smith'. (Hint: think about how to express "for all" using NOT EXISTS.)

## Student Answer
First let's get all courses taught by Smith
select * from Course where lecturer = 'Smith';

EXISTS is used in where condition to detect if a subquery contains any rows

For each student, we need to go through all of Smith's courses and check if a corresponding record exists in the Enrols table; if this is true for all then we can conclude that the student is enrolled in all of Smith's courses

for every course cid taught by Smith, there exists a record (cid, sid) for student sid
(!): there exists a course cid taught by Smith, where there is not a (cid, sid) for student sid

If we satisfy the (!) condition for a given student, then we should not include them; if we do not satisfy the (!) condition then we should include them. Bubble logic.


select name from Student
    where not exists (
    select Course.cid from Course
    where lecturer = 'Smith'
    AND not exists (
        select * from Enrols
        where Enrols.sid = Student.sid and Enrols.cid = Course.cid
    )
)

## Model Answer
To express "enrolled in ALL courses by Smith", use relational division via double NOT EXISTS — negate "there exists a Smith course where this student is NOT enrolled":

```sql
SELECT S.name FROM Student S
WHERE NOT EXISTS (
    SELECT * FROM Course C
    WHERE C.lecturer = 'Smith'
    AND NOT EXISTS (
        SELECT * FROM Enrols E
        WHERE E.sid = S.sid AND E.cid = C.cid
    )
);
```

The outer NOT EXISTS checks: is there any Smith course this student missed? If no such course exists, the student is enrolled in all of them.

## Result: CORRECT

**Score**: 0.95

## Feedback
Excellent answer. You correctly identified the double negation pattern (relational division) and wrote a fully correct query. Your reasoning walkthrough — decomposing the universal quantifier into its negated existential form and explaining the "bubble logic" — demonstrates deep understanding of how SQL handles "for all" conditions. The only reason this isn't a perfect 1.0 is minor: using table aliases (e.g., `S`, `C`, `E`) would improve readability, and the initial standalone `SELECT *` query wasn't necessary. But the core logic is flawless.
