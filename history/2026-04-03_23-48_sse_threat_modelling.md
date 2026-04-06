# Question: Security policy and threat modelling
**Paper**: P2
**Module**: Software and Security Engineering
**Topic ID**: sse_threat_modelling
**Date**: 2026-04-03 23:48
**Score**: 0.5

## Question
A university is building an online exam system. Students log in with their university username and password to take timed exams. Exam questions are stored on a central server. Invigilators can view students' screens during the exam. After the exam, lecturers upload marks which are then stored and visible to students through the same portal.

(a) Identify **three distinct threat actors** who might attack this system. For each, describe:
    - Who they are
    - What their goal would be
    - One concrete attack they might attempt

(b) For a security analysis, we distinguish between **assets**, **threats**, **vulnerabilities**, and **mitigations**. Using the exam system as context, give one example of each.

(c) Propose **three specific technical or procedural security controls** for this system. For each, identify which threat from (a) it primarily addresses and any usability or cost trade-off it introduces.

(d) The university proposes to log all keystrokes during the exam to detect cheating. Briefly analyse this proposal from a **privacy** perspective: what data is collected, who can access it, and what could go wrong?

## Student Answer
a) Students themselves may attack the system, with the goal of falsely achieving a high mark. They may use social engineering to gain unauthroised access to the exam questions stored on the central server, in order to prepare in advance.

Malicious attackers may be interested in extracting the school's performance data (e.g. for monetary/information reasons), so they may use SQL injection to bypass the login screen and view individual students' marks.

A rival school may wish to harm the school's reputation, aiming to sabotage the student's marks. They may use a DOS attack (sending in many requests such that the school server cannot handle the load and slows down) to make the students' systems unresponsive durign the exam.

b) Asset: Something that is worth value, e.g. a computer or some personal data
Threat: A danger to a system, e.g. a malicious hacker sending in a DOS attack.
Vulnerabiity: An issue within the system which can be exploited by a malicious party to gain unauthorised access to the system.
Mitigations: Security control put in place to attempt to prevent malicious attacks, e.g. using stronger passwords or firewalls.

c)
    - Firewall: Monitors requests in and out of the network, which can help prevent phishing attacks (emails caught by firewall before being distributed to local network). This can also block useful external requests though.

    - Education about network security: Helps reduce the threat of social engineering, e.g. people giving out their passwords to others; although this will require time and teaching resources.

    - Using SQL parameters to add user given strings into queries (e.g. username and password) rather than directly embedding strings. This helps to prevent SQL injection attacks, and does not introduce many tradeoffs as it is simply the intended practice.

d) From a privacy perspective, this is very invasive to the students accounts.

If the keylogger is 'hijacked' by a malicious attacker then they could log all the keystrokes the student types into websites. E.g. their university username and password.

Additionally, if there is a bug with removing the keylogger after the exams then the university risks breaking Data Protection Laws. Keyloggers collect all keystrokes on your computer, meaning they can trace your entire digital workflow.

Ideally, only a select group of invigilators can access these keystrokes, and all data is deleted after the exam concludes.

## Model Answer
**(a)** Three threat actors: (1) **Students** — goal: gain unfair advantage; attack: exploit a server vulnerability or bribe staff to obtain exam questions in advance. (2) **Insiders (e.g. disgruntled staff/invigilator)** — goal: leak or alter exam content/marks; attack: abuse privileged database access to change grades. (3) **External attackers** — goal: steal personal data or disrupt the exam; attack: SQL injection on the login portal to extract the student database.

**(b)** Asset: the exam question bank and student marks database. Threat: an external attacker attempting SQL injection. Vulnerability: the login form concatenates user input directly into SQL queries without parameterisation. Mitigation: using parameterised queries (prepared statements) to prevent SQL injection.

**(c)** (1) Multi-factor authentication for all users — addresses student impersonation; trade-off: added friction and cost of token/app deployment. (2) Role-based access control with least privilege — addresses insider threats (staff altering marks); trade-off: administrative overhead in managing roles. (3) Rate limiting and DDoS mitigation (e.g. CDN/WAF) — addresses DoS attacks from external parties; trade-off: may throttle legitimate users during peak exam times.

**(d)** Keystroke logging captures everything typed — not just exam answers but also passwords, personal messages, and sensitive data entered during the session. Access should be restricted to authorised invigilators only. Risks: disproportionate data collection violating GDPR's data minimisation principle; a breach would expose highly sensitive behavioural data; scope creep if logs are retained or repurposed beyond cheating detection; chilling effect on students. A proportionate alternative would be to log only exam-application activity, not system-wide keystrokes.

## Result: PARTIAL

**Score**: 0.5

## Feedback
**What was done well:**
- Part (a): Valid identification of students and external attackers as threat actors, with appropriate attack examples (social engineering, SQL injection, DoS).
- Part (c): Parameterised queries as a control is a strong, specific answer. Trade-offs were identified for each control.
- Part (d): Correctly identified risks of keylogger hijacking and data protection law violations.

**What needs improvement:**
- Part (a): "Rival school" is an unrealistic threat actor for a Tripos answer — an **insider threat** (staff member, invigilator) is far more standard and examinable. Insider threats are a core concept in threat modelling.
- Part (b): This was the weakest section. The question asked for **specific examples from the exam system**, but you gave generic textbook definitions. You should have said something like: "Asset: the exam question bank; Vulnerability: the login form concatenates user input into SQL queries; Threat: SQL injection by an external attacker; Mitigation: parameterised queries." Always tie examples to the scenario.
- Part (c): "Firewall" is vague — a better answer would specify what kind (WAF, network firewall) and exactly what it blocks. The link between firewall and phishing is tenuous.
- Part (d): Missing key concepts: **GDPR data minimisation**, **proportionality**, the distinction between logging exam-app keystrokes vs. system-wide keystrokes, and the concept of **scope creep**. The analysis should be more structured around what/who/what-could-go-wrong as the question directed.

**Key topics to review:** Insider threats in threat modelling; applying security concepts to specific scenarios (not just definitions); GDPR principles (data minimisation, proportionality, purpose limitation).
