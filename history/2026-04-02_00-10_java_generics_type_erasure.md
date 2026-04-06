# Question: Java generics and type erasure (RECALL)
**Paper**: P1
**Module**: Object-Oriented Programming
**Topic ID**: java_generics_type_erasure
**Date**: 2026-04-02 00:10
**Score**: 0.8

## Question
Consider this generic method:

```java
public static <T> T[] toArray(List<T> list) {
    T[] array = new T[list.size()];  // Line A
    for (int i = 0; i < list.size(); i++) {
        array[i] = list.get(i);
    }
    return array;
}
```

1. Line A does not compile. Why not?
2. How would you fix this method so it works?

## Student Answer
1. You cannot initialise an array using the generic type parameter because java strips a generic's type parameter at runtime, and arrays need to know their element's types.

2. You would need to explicitly take in the class of T as a parameter, and then use this class to create a new object, and then use this instance to initialise the array.

## Model Answer
1. new T[list.size()] doesn't compile because type erasure removes T at runtime, and arrays need their element type to be known at runtime (arrays are reified).

2. Pass in Class<T> clazz and use Array.newInstance(clazz, list.size()) from java.lang.reflect to create the array at runtime.

## Result: CORRECT

## Feedback
Big improvement from last time (0.45 → 0.8). Part 1 is spot on — correctly connected type erasure to why arrays can't use T. Part 2 got the key insight (pass in Class<T>), though the specific mechanism is Array.newInstance() from the reflection API.
