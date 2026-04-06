# Question: Keys, foreign keys, referential integrity
**Paper**: P3
**Module**: Databases
**Topic ID**: db_keys_referential_integrity
**Date**: 2026-04-05 16:00
**Score**: 0.5

## Question
A table `Enrolments(student_id, course_id, year, grade)` references `Students(student_id, name)` and `Courses(course_id, title)`. What are the candidate keys, primary key, and foreign keys of `Enrolments`? If a student is deleted from `Students`, what are the different referential integrity enforcement strategies the DBMS can apply, and what are the tradeoffs between them?

## Student Answer
A candidate key is any set of fields which uniquely identifies every record. Assuming year is referring to the year which the student is currently in, the set of candidate keys for Enrolments is { {student_id, course_id, year, grade}, {student_id, course_id, year}, {student_id, course_id, grade} }.

The primary key is a minimum size candidate key; e.g. student_id, course_id, year.

Foreign keys are a field in the table which refer to primary keys of another table, e.g. student_id in Enrolments referring to student_id in table Students.

If a student is deleted from Students then we can delete all references via foreign keys in other tables via CASCADE (deletes all references). The alternative is REJECT, which prevents us from deleting student records in Student if a foreign key to the given student_id exists in other tables in the DB.

CASCADE means we can delete elements freely but have to worry about deleting associated data in other tables unwantedly; reject protects the data across other tables but makes it more difficult to delete records from a table.

## Model Answer
**Candidate keys**: A candidate key is a *minimal* set of attributes that uniquely identifies every tuple — no proper subset is also a key. Assuming a student takes a course at most once per year, the only candidate key is **(student_id, course_id, year)**. Grade doesn't help with uniqueness (two students could share a grade), and {student_id, course_id, year, grade} is a superkey but not a candidate key (not minimal).

**Primary key**: (student_id, course_id, year) — the designer's chosen candidate key. A primary key is not "the smallest candidate key"; it's whichever candidate key you designate. When there's only one candidate key, the choice is trivial.

**Foreign keys**: student_id → Students(student_id), course_id → Courses(course_id).

**Referential integrity strategies on DELETE**:
1. **RESTRICT/NO ACTION**: Reject the deletion if any referencing rows exist. Safe but inflexible.
2. **CASCADE**: Delete all referencing rows. Convenient but risks unintended data loss propagating through chains of foreign keys.
3. **SET NULL**: Set the foreign key column(s) to NULL. Preserves the row but loses the association. Only works if the FK column is nullable.
4. **SET DEFAULT**: Set to a default value. Rarely used; requires a meaningful default to exist.

Tradeoffs: RESTRICT is safest (no silent data loss) but requires manual cleanup. CASCADE is convenient but dangerous in deep FK chains. SET NULL preserves records but creates orphaned data needing cleanup.

## Result: PARTIAL

**Score**: 0.5

## Feedback
Foreign key definition and examples are correct. The CASCADE vs RESTRICT tradeoff discussion shows practical understanding.

Key issues: (1) Candidate key definition is missing **minimality** — a candidate key must be a minimal set (no proper subset is also a key). Because of this, {student_id, course_id, year, grade} is a superkey, not a candidate key. (2) Primary key is not "the minimum size candidate key" — it's the candidate key chosen by the designer as the main identifier. All candidate keys are already minimal by definition. (3) You identified only 2 of the 4 standard referential integrity strategies — missed SET NULL and SET DEFAULT, which are commonly examined.
