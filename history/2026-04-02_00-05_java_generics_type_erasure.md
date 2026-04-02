# Question: Java generics and type erasure
**Paper**: P1
**Module**: Object-Oriented Programming
**Topic ID**: java_generics_type_erasure
**Date**: 2026-04-02 00:05
**Score**: 0.45

## Question
Consider the following Java code:

```java
List<String> strings = new ArrayList<>();
List<Integer> ints = new ArrayList<>();

System.out.println(strings.getClass() == ints.getClass());
```

1. What does this print, and why?
2. What is type erasure, and what practical consequence does it have for writing generic code in Java? Give one specific thing you **cannot** do inside a generic class `MyClass<T>` because of type erasure.

## Student Answer
1. They both return array list since generics ignore their assigned types.
2. Type erasure is the concept I just talked about; generics ignore their incoming type at runtime, so you cannot do safe type specific operations within a generic.

## Model Answer
1. It prints `true`. Due to type erasure, the compiler removes all generic type parameters before runtime. Both `List<String>` and `List<Integer>` become plain `ArrayList` at the bytecode level, so `getClass()` returns the identical `java.util.ArrayList` class object for both.

2. Type erasure is the process by which the Java compiler removes all generic type information at compile time, replacing type parameters with their bounds (usually `Object`). At runtime, there is no record of what `T` was. Specific things you cannot do inside `MyClass<T>`: `new T()`, `new T[]`, `instanceof T`, and `T.class` — because `T` is erased to `Object`.

## Result: PARTIAL

## Feedback
You have the right intuition — you understand that generic type info disappears at runtime. Two things to sharpen:
- Part 1: Be precise — it prints `true`, and the reason is that the compiler strips the type parameters (not that generics "ignore" them). The mechanism matters.
- Part 2: The question asked for a specific example of something you can't do, and "safe type specific operations" is too vague. Memorise the key restrictions: `new T()`, `new T[]`, `instanceof T`, and `T.class` are all illegal because `T` is erased to `Object`.
