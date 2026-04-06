# Question: Real-world security scenario analysis
**Paper**: P2
**Module**: Software and Security Engineering
**Topic ID**: sse_security_scenario_analysis
**Date**: 2026-04-02 00:11
**Score**: 0.8

## Question
A web application lets users log in with a username and password. The backend constructs SQL queries like this:

query = "SELECT * FROM users WHERE username = '" + input_username + "' AND password = '" + input_password + "'"

1. What type of attack is this code vulnerable to, and how would an attacker exploit it? Give a concrete example of what they could type into the username field.
2. What is the correct defence against this attack?

## Student Answer
1. This code is vulnerable to an sql injection attack; specifically, the attacker could write something like username = "something" and password = "password'; [malicious sql command];"

2. To defend against this attack you should not embed the user given strings directly onto the sql query, but rather inject via the .(?, ?, ?) syntax. Or the user given data could be passed through a validation function to ensure it doesn't contain any sql code.

## Model Answer
1. SQL injection. An attacker types into username: ' OR '1'='1' --
   This produces: SELECT * FROM users WHERE username = '' OR '1'='1' --' AND password = '...'
   The -- comments out the password check, '1'='1' is always true, bypassing authentication.

2. Parameterised queries (prepared statements) — the (?, ?) syntax. The database treats parameters as data, never as code. Input validation is a secondary defence but weaker.

## Result: CORRECT

## Feedback
- Part 1: Correct attack type. Example works but could be sharper — show the resulting query and use ' OR '1'='1' -- as the classic example.
- Part 2: Got both defences. The (?, ?) syntax is called parameterised queries / prepared statements — remember that term. Input validation is valid but secondary.
