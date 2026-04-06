# Question: Conservative fields and scalar potentials
**Paper**: NST_Maths_P2
**Module**: Vector Calculus
**Topic ID**: vc_conservative_fields
**Date**: 2026-04-03 11:52
**Score**: 0.7

## Question
Consider the vector field F = (2xy + z^2, x^2 + 2yz, 2xz + y^2).

(a) Verify that F is conservative by computing curl F.
(b) Find a scalar potential phi such that F = grad(phi).
(c) Using your potential, evaluate the line integral of F.dr from (0,0,0) to (1,2,3) along any path. Explain why the choice of path does not matter.

## Student Answer
a) Curl(F) = 0
Therefore field is conservative (working is on separate piece of paper)

b) Scalar potential function f = x^2y + xz^2 + y^2z

c) Since we are evaluating a line integral within a conservative field, the path we take between the endpoints does not matter (we are simply navigating across a scalar potential field)

Therefore I = f(1, 2, 3) - f(0, 0, 0) = 2 + 9 + 12 - 0 = 23

## Model Answer
(a) curl F = (dF3/dy - dF2/dz, dF1/dz - dF3/dx, dF2/dx - dF1/dy) = (2y - 2y, 2z - 2z, 2x - 2x) = (0,0,0). Since curl F = 0, F is conservative.

(b) Integrate dF/dx = 2xy + z^2 to get phi = x^2y + xz^2 + g(y,z). Then d(phi)/dy = x^2 + g_y = x^2 + 2yz, so g_y = 2yz, giving g = y^2z + h(z). Then d(phi)/dz = 2xz + y^2 + h'(z) = 2xz + y^2, so h'(z) = 0. Therefore phi = x^2y + xz^2 + y^2z.

(c) phi(1,2,3) - phi(0,0,0) = (1*2 + 1*9 + 4*3) - 0 = 2 + 9 + 12 = 23. The path does not matter because F is conservative (curl F = 0 on simply connected R^3), so the line integral depends only on the endpoints.

## Result: PARTIAL

**Score**: 0.7

## Feedback
All final answers are correct. The potential phi = x^2y + xz^2 + y^2z is right, and the evaluation phi(1,2,3) = 23 is computed correctly with clear arithmetic. The explanation of path independence is sound. The main issue: part (a) explicitly asks you to "compute curl F" but you wrote "working is on separate piece of paper." In an exam, this earns zero marks for that part -- the examiner can only mark what's on the page. Always write out the six partial derivatives. Otherwise, strong conceptual understanding demonstrated.
