# Question: Inheritance and class hierarchy design
**Paper**: P1
**Module**: Object-Oriented Programming
**Topic ID**: java_inheritance_hierarchy
**Date**: 2026-04-04 12:31
**Score**: 0.6

## Question
(a) In Java, you can extend at most one class but implement multiple interfaces. Explain why Java imposes this restriction. What specific problem (related to multiple inheritance in languages like C++) does it avoid?

(b) You are designing a system with `Bird`, `Penguin`, `FlyingFish`, and `Airplane`. All can either fly, swim, or both. A junior developer proposes: `abstract class Flyer` with a `fly()` method, and `abstract class Swimmer` with a `swim()` method, then have classes extend one and implement the other. Why doesn't this work cleanly in Java? Propose a design using interfaces (and optionally abstract classes) that handles all four entities.

(c) When should you prefer an abstract class over an interface in Java? Give a concrete criterion (not just "when you want shared state") and explain why an interface cannot fulfil that role.

## Student Answer
a) Java prevents multiple inheritance for classes to avoid the diamond problem: if 2 parent classes share a common ancestor then there is ambiguity about whether there is 1 or 2 instances of the common ancestor class. Furthermore, if 2 parent classes override the common ancestors methods and state differently, there is ambiguity over which method version the child class inherits.

Interfaces have no mutable state, they simply provide a contract of method signitures and constant values. Therefore, implementing interfaces doesn't suffer from the same problem as there is no ambiguity over different method implementations with the same signiture (as there is no implementation code). Since all attributes are final, we don't have to worry about whether there are 1 or 2 separate instances of a common grandparent ancestor interface.

b) Java doesn't support multiple inheritance for classes, so the FlyingFish class would not be able to extend both the Flyer and Swimmer classes.

This would also lead to assymetical design which is generally bad practice (which of Flyer or Swimmer do we extend or implement).

Java does however support implementing multiple interfaces, so we can define Flyer and Swimmer interfaces with the fly() and swim() method signitures.
We can use default methods to actually provide an implementation of both functions, or we can use implement separate FlyerImpl and SwimmerImpl classes, then store either/both instances via composition within the Bird, Penguin, FlyingFish and Airplane classes as required.

c) An abstract class supports storing mutable state (attributes), but only allows defining method signitures (no actual implementation code). In constrast, interfaces do not support storing mutable state.

You may wish to use an abstract class if you wish for child classes to be able to store mutable state. E.g. defining an abstract class TwoPlayerGame with int attributes p1Score and p2Score (and relevant methods to implement a generic 2 player game).

All subclasses will now have access to these state variables to keep track of both players' scores.

Using an interface does not allow for mutable state (only constant final attributes, which would not be suitable here).

## Model Answer
(a) Java prohibits multiple class inheritance to avoid the **diamond problem**: if class D extends both B and C, which both extend A, then D would inherit two copies of A's state and potentially conflicting method implementations. There is no unambiguous way to resolve which version of an overridden method or which copy of a field D should use. Interfaces avoid this because they carry no mutable instance state and (traditionally) no method implementations — only method signatures. When two interfaces declare the same method signature, the implementing class must provide exactly one implementation, eliminating ambiguity.

(b) The proposal fails because FlyingFish needs both `fly()` and `swim()`, requiring it to extend both abstract classes — which Java forbids. The clean design: define `interface Flyer { void fly(); }` and `interface Swimmer { void swim(); }`. Then: `Bird implements Flyer`, `Penguin implements Swimmer`, `FlyingFish implements Flyer, Swimmer`, `Airplane implements Flyer`. Each class provides its own implementation of the required methods. If shared implementation is desired, use composition (e.g., a `FlyingBehavior` helper class) rather than inheritance.

(c) Prefer an abstract class when you need to provide **shared concrete method implementations that depend on mutable instance state**. Abstract classes can have constructors, instance fields, and concrete methods that use those fields — interfaces cannot have constructors or mutable instance fields. For example, an abstract class `AbstractGame` with fields `int score` and a concrete method `incrementScore()` cannot be replicated with an interface, because interfaces cannot hold per-instance mutable state. Note: abstract classes absolutely CAN have concrete methods with full implementations — this is one of their primary advantages over interfaces.

## Result: PARTIAL

**Score**: 0.6

## Feedback
**Part (a):** Strong answer. You correctly explained the diamond problem — ambiguity over inherited state and method implementations. Your explanation of why interfaces avoid this is mostly correct, though note that since Java 8, interfaces CAN have default methods with implementation code, which does reintroduce a limited form of the diamond problem (resolved by requiring the implementing class to override the conflicting method).

**Part (b):** You correctly identified why the proposed design fails and suggested good alternatives (interfaces + default methods or composition). However, the question asked you to "propose a design that handles all four entities" — you should have explicitly stated which interfaces each class implements: Bird implements Flyer, Penguin implements Swimmer, FlyingFish implements Flyer & Swimmer, Airplane implements Flyer.

**Part (c):** You have a **significant misconception** here. You wrote that abstract classes "only allow defining method signatures (no actual implementation code)" — this is **wrong**. Abstract classes CAN and typically DO have concrete methods with full implementations. That's one of their key advantages over interfaces. An abstract class can have a mix of abstract methods (no body) and concrete methods (with body). Your criterion of mutable state is valid, and your TwoPlayerGame example is good, but the incorrect claim about abstract classes not having implementation code is a fundamental error you need to correct.

**Key topics to review:** What abstract classes can contain (concrete methods, constructors, instance fields); default methods in interfaces (Java 8+); how to present a complete class hierarchy design.

## Student Questions
**"abstract interface vs abstract class vs interface in Java?"**
In Java: An **interface** defines a contract — method signatures, constants (`public static final`), and since Java 8, `default` methods (with implementation) and `static` methods. An **abstract class** is a class that cannot be instantiated; it can have constructors, mutable instance fields, concrete methods, and abstract methods. The keyword `abstract` before `interface` is redundant — all interfaces are implicitly abstract. Key differences: (1) A class can implement multiple interfaces but extend only one class. (2) Interfaces cannot have constructors or mutable instance state. (3) Abstract classes can have any access modifiers on members; interface methods are implicitly `public`. Choose an interface for defining capabilities ("can fly", "is serializable"); choose an abstract class for sharing implementation with mutable state among related classes.
