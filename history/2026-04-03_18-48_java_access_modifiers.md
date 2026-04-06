# Question: Access modifiers (public/private/protected/default)
**Paper**: P1
**Module**: Object-Oriented Programming
**Topic ID**: java_access_modifiers
**Date**: 2026-04-03 18:48
**Score**: 0.65

## Question
Java has four access levels: `public`, `protected`, package-private (default, no keyword), and `private`.

(a) For each of the four access levels, state which of the following can access the member:
    - The class itself
    - A subclass in the same package
    - A non-subclass in the same package
    - A subclass in a different package
    - An unrelated class in a different package

(b) Consider the following class design:

```java
public class BankAccount {
    public String ownerName;
    public double balance;
    public double interestRate;
}
```

Identify what is wrong with the access modifiers used here, and rewrite the class with appropriate visibility. Justify each choice.

(c) A field is declared `protected int count` in a class `Base`. A subclass `Derived` in a **different** package tries to access `count` via a reference of type `Base` (not `Derived`). Will this compile? Explain the rule.

(d) What does the `final` keyword do when applied to a (i) field, (ii) method, (iii) class? Give a one-sentence answer for each.

## Student Answer
a) Class itself: private, default, protected, public
Subclass same package: default, protected, public
Non-subclass same package: default, protected, public
Subclass different package: protected, public
Unrelated class: public

b) All of the class's attributes are public.

This is violating the OOP concept of encapsulation, which refers to keeping internal state of a class private and only allowing access via getters and setters.

New class design
public class BankAccount {
    private String ownerName;
    private double balance;
    private double interestRate;
    
    //there would be a constructor to load initial values
    
    //getters
    public String getName() { return ownerName; }
    public double getBalance() { return balance; }
    public double getInterestRate() { return interestRate; }
    
    //setters (with validation on balance)
    public void setName (String n) { ownerName = n; }
    
    public void setBalance (double b) {
        if (b < 0) {
            throw new IllegalArgumentException("Cannot have a negative balance")
            //assuming no overdraft
        }
        balance = b;
    }
    
    public void setInterestRate (double i) {
        //if we wanted validation on interet rate we could also add it
        interestRate = i;
    }
}

This new design is much better. Encapsulation enables us to perform validation within setters to prevent unexpected values being set to internal state; encapsulation also allows us to refactor internal state and reduces likelihood of other developers accidentally changing an object's state (which can cause bugs).

c) So within a different package, we are working within a subclass Derived of Base. We have some Base object.

The location where you are trying to access an attribute doesn't matter, only the location where the reference object's class was created matters.

We have an object of type Base; since count is a protected attribute, we are able to access it from the Base object.

Being inside the derived class is irrelevant.

di) Final makes a field immutable (constant)
ii) Final prevents a method from being overwritten.
iii) Final prevents a class from being sub-classed.

## Model Answer
(a) Access table:
- **private**: class itself only
- **default (package-private)**: class itself, subclass in same package, non-subclass in same package
- **protected**: class itself, subclass in same package, non-subclass in same package, subclass in different package
- **public**: all five

(b) All fields are public, violating encapsulation. Fields should be `private` with public getters and controlled setters (e.g., validation on `balance` to prevent negative values). This allows the internal representation to change without breaking external code.

(c) **No, it will not compile.** JLS §6.6.2 specifies that protected access from a different package is only allowed when the access is through a reference whose type is the subclass (or a subtype of it). So `Derived` can access `this.count` or `((Derived) ref).count`, but NOT `baseRef.count` where `baseRef` is of type `Base`. This rule prevents a subclass from accessing protected members of *arbitrary* instances of the superclass that it doesn't "own."

(d)
- (i) A `final` field cannot be reassigned after initialisation.
- (ii) A `final` method cannot be overridden by subclasses.
- (iii) A `final` class cannot be extended (subclassed).

## Result: PARTIAL

**Score**: 0.65

## Feedback
Parts (a), (b), and (d) are all strong. Your access table is correct, your BankAccount redesign demonstrates good understanding of encapsulation with validation, and your `final` answers are accurate (minor note: the precise term is "overridden" not "overwritten," but the meaning is clear).

**Part (c) is incorrect.** The answer is that it will **not** compile. Java's protected access rule (JLS §6.6.2) has a subtlety: from a different package, a subclass can only access protected members through a reference of its own type (or a subtype), not through a reference of the superclass type. So inside `Derived`, `this.count` works, but `new Base().count` does not. The rule exists to prevent a subclass from reaching into arbitrary superclass instances it doesn't control. This is a commonly tested edge case — worth revisiting.
