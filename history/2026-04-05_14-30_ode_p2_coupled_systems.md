# Question: Coupled first-order ODE systems
**Paper**: NST_Maths_P2
**Module**: ODEs (P2)
**Topic ID**: ode_p2_coupled_systems
**Date**: 2026-04-05 14:30
**Score**: 0.6

## Question
Consider the coupled system:

dx/dt = 3x − 4y
dy/dt = x − y

with x(0) = 2, y(0) = 1.

Eliminate y to derive a single second-order ODE in x, solve it, and then find y(t). What type of behaviour does this system exhibit, and why?

## Student Answer
[Image: /Users/aryaask/Desktop/Working-2664.jpg]
<extracted content>
From ẋ = 3x − 4y, rearranged to y = ¼(−ẋ + 3x).

Differentiated ẋ: ẍ = 3ẋ − 4(x − y) = 3ẋ − 4x − ẋ + 3x, giving ẍ = 2ẋ − x, i.e. ẍ − 2ẋ + x = 0.

Auxiliary equation: (r − 1)² = 0 ⟹ r = 1 (repeated root).

General solution: x = (A + Bt)eᵗ.

Then y = ¼(−ẋ + 3x):
ẋ = Beᵗ + (A + Bt)eᵗ
y = −¼[Beᵗ + (A + Bt)eᵗ] + ¾(A + Bt)eᵗ
  = −¼Beᵗ − ¼Aeᵗ − ¼Bteᵗ + ¾Aeᵗ + ¾Bteᵗ
y = (½A − ¼B)eᵗ + ½Bteᵗ

∀ A, B ∈ ℝ.

As t → ∞, teᵗ term dominates, so x → Bteᵗ, y → ½Bteᵗ, i.e. x → 2y.
</extracted content>

## Model Answer
From ẋ = 3x − 4y, rearrange: y = ¼(3x − ẋ). Differentiate and substitute into ẏ = x − y:

ẍ = 3ẋ − 4ẏ = 3ẋ − 4(x − y) = 3ẋ − 4x + (3x − ẋ) = 2ẋ − x

So ẍ − 2ẋ + x = 0. Auxiliary equation: (r−1)² = 0, giving a repeated root r = 1.

General solution: x = (A + Bt)eᵗ, then y = ¼(3x − ẋ) = (½A − ¼B + ½Bt)eᵗ.

Applying initial conditions x(0) = 2, y(0) = 1:
- x(0) = A = 2
- y(0) = ½A − ¼B = 1 − ¼B = 1, so B = 0

Therefore: x(t) = 2eᵗ, y(t) = eᵗ.

The system has a repeated eigenvalue λ = 1 > 0, making the origin an unstable degenerate/improper node. Both x and y grow exponentially with x/y = 2 for all t. Since B = 0, the teᵗ term vanishes — the trajectory moves radially outward along the eigenvector direction.

## Result: PARTIAL

**Score**: 0.6

## Feedback
The elimination method is clean and correct — you correctly derived ẍ − 2ẋ + x = 0, found the repeated root r = 1, wrote the general solution x = (A + Bt)eᵗ, and correctly computed y in terms of A and B. The algebra is solid throughout.

However, you didn't apply the initial conditions x(0) = 2, y(0) = 1, which the question explicitly asked for. This is significant because applying them reveals B = 0, which fundamentally changes the behaviour — there's no teᵗ term at all. Your asymptotic analysis (x → 2y as teᵗ dominates) is correct for the general case but wrong for these specific ICs. You also didn't identify the type of critical point (unstable degenerate node from repeated positive eigenvalue).
