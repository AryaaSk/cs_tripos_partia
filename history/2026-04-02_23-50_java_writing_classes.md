# Question: Writing Java classes from specification
**Paper**: P1
**Module**: Object-Oriented Programming
**Topic ID**: java_writing_classes
**Date**: 2026-04-02 23:50
**Score**: 0.6

## Question
You are given this specification:

A `BankAccount` has a holder name (String) and a balance (double, initially 0). It supports:
- `deposit(double amount)` — adds to balance; throws `IllegalArgumentException` if amount is negative
- `withdraw(double amount)` — subtracts from balance; throws `IllegalArgumentException` if amount is negative or exceeds balance
- `getBalance()` — returns current balance

1. Write the Java class implementing this specification. Choose appropriate access modifiers for all fields and methods.
2. Explain why you chose those access modifiers for the fields.

## Student Answer
1)
class BankAccount {
    prviate String name;
    private double balance;
    //can we initialise attributes here? or does it need to be in the constructor
    
    public BankAccount (String n) {
        name = n;
        balance = 0;
    }
    
    public deposit (double amount) {
        if (amounmt < 0) {
            throw new IllegalArgumentException(); //brackets required?
            return; //return required?
        }
        
        balance = balabce + amount;
    }
    
    public withdraw (double amount) {
        if (amounmt < 0 || amount > balance) {
            throw new IllegalArgumentException();
            return;
        }
        
        balance = balance - amount;
    }
    
    public getBalance () {
        return balance;
    }
    
    //can also add getters and setters for name
}

2) In order to adhere to the OOP principle of encapsulation, the class's attributes use private access modifiers (which prevent any class other than the BankAcconut class from accessin them); the getters and setters use public acess modifiers (allowing any other class to access them).

This ensures that we keep the internal state hidden form external classes, which allows us to refactor the inner logic if required, validate set-requests on internal state (e.g. how we validate when withdrawing to prevent a negative balance), and abstracts away the inner state to other developers - which prevents accidental overwrites and bugs.

## Model Answer
```java
public class BankAccount {
    private String name;
    private double balance;

    public BankAccount(String name) {
        this.name = name;
        this.balance = 0;
    }

    public void deposit(double amount) {
        if (amount < 0) throw new IllegalArgumentException("Amount must be non-negative");
        balance += amount;
    }

    public void withdraw(double amount) {
        if (amount < 0 || amount > balance) throw new IllegalArgumentException("Invalid withdrawal");
        balance -= amount;
    }

    public double getBalance() { return balance; }
}
```
Fields are `private` to enforce encapsulation — external code must use methods, allowing validation and hiding implementation details.

## Result: PARTIAL

**Score**: 0.6

## Feedback
**What was right:** The overall class structure is correct — private fields, public constructor, public methods, and the validation logic in deposit/withdraw is sound. Your encapsulation explanation in part 2 is excellent and demonstrates genuine understanding of *why* we use access modifiers, not just *what* they do.

**What was wrong:**
- **Missing return types on methods** — this is the most significant issue. `deposit` and `withdraw` need `void` as a return type, and `getBalance` needs `double`. Without these, the code won't compile. In Java, every method must declare its return type.
- **Unreachable code after `throw`** — `return` after `throw new IllegalArgumentException()` is unreachable and will cause a compiler error. Once an exception is thrown, execution leaves the method immediately. You do NOT need a `return` after a `throw`.
- **Typos** (`prviate`, `amounmt`, `balabce`) — in an exam these would cost marks if the examiner can't tell whether you know the correct syntax.

**What to review:** Focus on Java method signatures — the pattern is `accessModifier returnType methodName(params)`. Also remember that `throw` immediately exits the method (or enters a catch block), so no `return` is needed.

## Student Questions
**"Can we initialise attributes here? or does it need to be in the constructor?"** — Yes, you can initialise fields at their declaration point (e.g., `private double balance = 0;`). This is called a field initializer. It runs before the constructor body. For simple default values like 0 or null, either approach works. Use the constructor when the initial value depends on a parameter.

**"Brackets required?" (on `IllegalArgumentException()`)** — Yes, the parentheses `()` are required because you are calling a constructor to create a new exception object. You can optionally pass a message string: `new IllegalArgumentException("Amount must be non-negative")`.

**"Return required?" (after throw)** — No. `throw` immediately transfers control out of the method (to the caller's catch block or up the call stack). Any code after `throw` in the same block is unreachable and will cause a compilation error.
