# Question: Stationary points of f(x,y)
**Paper**: NST_Maths_P1
**Module**: Partial Differentiation
**Topic ID**: pd_stationary_points
**Date**: 2026-04-05 16:15
**Score**: 0.45

## Question
Find and classify all stationary points of f(x,y) = x³ − 3xy + y³. State the conditions on the Hessian determinant H and f_xx that distinguish between a local minimum, local maximum, and saddle point — and explain why H alone is not sufficient for classification.

## Student Answer
[Image: /Users/aryaask/Downloads/Working 2.pdf, page 1]
<extracted content>
f(x,y) = x³ - 3xy + y³
fx = 3x² - 3y
fy = -3x + 3y²

Set fx = 0, fy = 0:
3x² = 3y → x² = y
x = y²

∴ y⁴ = y ⟹ y(y³ - 1) = 0 ⟹ y(y-1)(y² + y + 1) = 0
Discriminant of y² + y + 1: Δ = 1 - 4 = -3 < 0 (no real roots)

∴ y = 0, 1
  x = 0, ±1

∴ Stationary points: (0,0), (-1,1), (1,1)

Hessian Matrix H = [[fxx, fxy], [fyx, fyy]]
fxx = 6x
fxy = fyx = -3
fyy = 6y
|H| = fxx·fyy - fxy·fyx

(Answer incomplete — did not evaluate H at stationary points, did not classify, did not explain why H alone is insufficient)
</extracted content>

## Model Answer
fx = 3x² - 3y = 0 and fy = -3x + 3y² = 0. From fx: y = x². Substituting into fy: x = x⁴, so x(x³-1) = 0, giving x = 0 or x = 1.

**Stationary points**: (0,0) and (1,1) only.

Second derivatives: fxx = 6x, fxy = -3, fyy = 6y. Hessian determinant: H = fxx·fyy - (fxy)² = 36xy - 9.

**At (0,0)**: H = 0 - 9 = -9 < 0 → **saddle point**.
**At (1,1)**: H = 36 - 9 = 27 > 0 and fxx = 6 > 0 → **local minimum**.

**Classification conditions**:
- H > 0 and fxx > 0 → local minimum
- H > 0 and fxx < 0 → local maximum
- H < 0 → saddle point
- H = 0 → inconclusive

**Why H alone is insufficient**: When H > 0, you know the point is an extremum (not a saddle), but H doesn't tell you whether it's a max or min. You need the sign of fxx (or equivalently fyy) to distinguish: positive curvature in x means the surface curves upward → minimum; negative → maximum.

## Result: PARTIAL

**Score**: 0.45

## Feedback
Partial derivatives are correct. The method to find stationary points is right — substituting to get y⁴ = y and factoring to eliminate complex roots is well done.

Three issues: (1) **Spurious stationary point (-1,1)**: from y = 0,1 you correctly get x = y² so x = 0 or x = 1. There's no x = -1; check: if x = -1, y = x² = 1, but then x = y² = 1 ≠ -1. (2) **Classification not completed** — you set up the Hessian correctly but didn't evaluate it at the stationary points or classify them. (3) **Didn't answer** why H alone is insufficient for classification (need sign of fxx to distinguish max from min when H > 0).
