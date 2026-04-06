# Question: Writing Java classes from specification
**Paper**: P1
**Module**: Object-Oriented Programming
**Topic ID**: java_writing_classes
**Date**: 2026-04-03 12:06
**Score**: 0.55

## Question
[This is an active recall question. You previously scored 0.60 on a similar question about writing a BankAccount class -- the main issues were missing return types, unreachable code after throw, and typos.]

You are given the following specification for an immutable `Fraction` class:

- A Fraction has a numerator (int) and denominator (int), stored in lowest terms (i.e., gcd of |numerator| and denominator is 1, and denominator is always positive).
- Constructor `Fraction(int num, int den)` throws `IllegalArgumentException` if den == 0.
- Method `Fraction add(Fraction other)` returns a new Fraction representing the sum.
- Method `String toString()` returns "num/den" (e.g., "3/4" or "-1/2").

Write the complete Java class. Pay careful attention to: correct method signatures (return types!), ensuring the constructor normalises the fraction, and that no code is unreachable.

## Student Answer
Immutable class, therefore ensure all state is private and there are no setters

What is a final class?
Do I need to make the fraction class public?

class Fraction {
    private int numerator;
    private int denominator;
    //does boxing int vs Integer apply automatically?
    
    //we will also need to implement a GCD function for use in normalisation later
    private int gcd (int a, int b) {
        //Euclid's GCD formula: gcd(a, b) = gcd(b % a, a) assuming a < b
        //break when a == 0
        if (a > b) {
            return gcd(b, a); 
        }
        
        if (a == 0) {
            return b;
        }
        else {
            return gcd(b % a, a);
        }
    }
    
    private int abs (int n) {
        if (n < 0) { return -1 * n; }
        return n;
    }
    
    public int getDen() { return denominator; }
    public int getNum() { return numerator; }
    
    public Fraction (int num, int den) {
        if (den == 0) {
            throw new IllegalArgumentException();
        }
        
        int GCD = gcd(abs(num), abs(den));
        numerator = num / GCD;
        denominator = den / GCD;
    }
    
    public Fraction add (Fraction other) {
        //use simple cross multiplication and rely on constructor to simplify
        return new Fraction( numerator * other.getDen() + other.getNum() * denominator, denominator * other.getDen() );
    }
    
    public String toString() {
        //how to convert int to string in Java
        //String(x) or x.toString()? for int x
        
        return numerator.toString() + "/" + denominator.toString();
    }
}

//which standard math functions can i use?

## Model Answer
A correct immutable `Fraction` class needs: (1) `private final int numerator, denominator;` fields marked `final` for true immutability, (2) a constructor that throws `IllegalArgumentException` if `den == 0`, computes the GCD of the absolute values, normalises to lowest terms, and ensures the denominator is always positive by negating both numerator and denominator if `den < 0`, (3) an `add` method using cross-multiplication: `new Fraction(this.numerator * other.denominator + other.numerator * this.denominator, this.denominator * other.denominator)`, and (4) a `toString()` method using string concatenation on primitives: `return numerator + "/" + denominator;` — since `int` is a primitive type, you cannot call `.toString()` on it.

## Result: PARTIAL

**Score**: 0.55

## Feedback
**What was right:** Good overall class structure — private fields, no setters, correct constructor validation with `IllegalArgumentException`. Your GCD implementation using Euclid's algorithm is correct and well-reasoned. The `add` method logic using cross-multiplication and delegating simplification to the constructor is a smart approach. You correctly identified this as an immutable class.

**What was wrong:**
1. **`numerator.toString()` won't compile.** `int` is a primitive type in Java — primitives have no methods. Use string concatenation (`numerator + "/" + denominator`) or `String.valueOf(numerator)`. This was flagged in your previous attempt as a recurring issue — pay close attention to the primitive vs. object distinction.
2. **Negative denominator not handled.** The spec explicitly states "denominator is always positive." If someone calls `new Fraction(1, -2)`, your code stores denominator as `-2`. You need: `if (den < 0) { num = -num; den = -den; }` before computing the GCD.
3. **Fields should be `final`** for true immutability (`private final int numerator;`).
4. **Missing `@Override` annotation** on `toString()` — good practice and catches typos.

**What to review:** Primitive types vs wrapper classes in Java (int vs Integer), and sign normalisation for fractions.

## Student Questions
**"What is a final class?"** — A `final` class is one that cannot be subclassed (extended). Declaring `public final class Fraction` prevents anyone from creating a subclass. For immutable classes, making the class `final` is good practice because it prevents subclasses from adding mutable state or overriding methods in ways that break immutability. Note: `final` on a *field* means it can only be assigned once (in the constructor), which is different from `final` on a class.

**"Do I need to make the Fraction class public?"** — It depends on whether other packages need to use it. If the class is in its own `.java` file, you'd typically declare it `public`. If it's a nested or package-private helper, you can omit `public`. For an exam answer, either is acceptable — the key is understanding that omitting `public` means package-private access.

**"Does boxing int vs Integer apply automatically?"** — Yes, Java has autoboxing: `int` ↔ `Integer` conversion happens automatically in most contexts (e.g., assigning `int` to an `Integer` variable, adding `int` to a `List<Integer>`). However, you cannot call methods on `int` primitives — that's why `numerator.toString()` fails. Autoboxing does NOT make primitives into objects inline; you need an explicit `Integer` variable or use utility methods like `Integer.toString(numerator)`.

**"How to convert int to string in Java"** — Three common ways: (1) `String.valueOf(n)`, (2) `Integer.toString(n)`, (3) `"" + n` (string concatenation). The simplest for your toString is just: `return numerator + "/" + denominator;` — Java auto-converts primitives to strings during concatenation.

**"Which standard math functions can I use?"** — `Math.abs()`, `Math.max()`, `Math.min()`, `Math.pow()`, etc. are all available in `java.lang.Math` (auto-imported). So you could replace your custom `abs` with `Math.abs(num)`. You don't need to implement your own.
