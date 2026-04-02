# Question: Keys, foreign keys, referential integrity
**Paper**: P3
**Module**: Databases
**Topic ID**: db_keys_referential_integrity
**Date**: 2026-04-02 00:08
**Score**: 0.6

## Question
Consider a university database with these two relations:

Student(sid, name, college, year)
Enrolment(sid, course_code, grade)

1. What is a primary key, and what is the primary key of each relation above?
2. What is a foreign key in Enrolment, and which relation does it reference?
3. Suppose we try to insert (999, 'CST', 'A') into Enrolment, but there is no student with sid = 999. What happens, and what is this constraint called?
4. What should happen if we delete a student from Student who has rows in Enrolment? Name two possible policies the DBMS could enforce.

## Student Answer
1. A primary key is a field or collection of fields in a table which uniquely identify every record in the table. sid in Student.

2. The foreign key in Enrolment is sid, enforcing a 1:many relationship between each student and their courses.

3. This would raise a 'key not found error', as there is no corresponding primary key in Student for the foreign key 999; this constraint is called consistency, i.e. maintaining referential integrity across tables.

4. The DBMS could implement delete-on-cascade, which would delete all corresponding enrollment records with the sid of the deleted student. Alternatively, the DBMS could just do nothing, but this will break consistency and referential integrity across the DB.

## Model Answer
1. A primary key is a minimal set of attributes that uniquely identifies each tuple in a relation. It must be unique and not null. Student: sid. Enrolment: (sid, course_code) — a composite key, since a student can enrol in multiple courses.

2. sid in Enrolment is a foreign key referencing Student(sid). It ensures every enrolment refers to an existing student.

3. The insert is rejected by the DBMS. This is a referential integrity constraint (or foreign key constraint) violation — every foreign key value must match an existing primary key in the referenced relation, or be null.

4. Two standard policies:
   - CASCADE: automatically delete all Enrolment rows for that student.
   - RESTRICT (or NO ACTION): refuse to delete the student while dependent Enrolment rows exist.
   - Other options: SET NULL, SET DEFAULT.

## Result: PARTIAL

## Feedback
- Part 1: Good definition, correct that sid is the key for Student. But missed that Enrolment's primary key is composite: (sid, course_code). A student can take multiple courses, so sid alone doesn't uniquely identify an enrolment row.
- Part 2: Correct.
- Part 3: Right idea — the insert is rejected due to referential integrity. But be precise: the DBMS rejects the insert, not a "key not found error".
- Part 4: CASCADE is correct. But the second option is wrong — the DBMS doesn't "do nothing and break integrity". The alternative is RESTRICT, which blocks the delete entirely. The DBMS never willingly breaks referential integrity.
