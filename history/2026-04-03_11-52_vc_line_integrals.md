# Question: Line integrals
**Paper**: NST_Maths_P2
**Module**: Vector Calculus
**Topic ID**: vc_line_integrals
**Date**: 2026-04-03 11:52
**Score**: 0.7

## Question
[This is an active recall question. You previously scored 0.65 on a line integral question -- the main issue was an incorrect scalar potential computation (writing x^2*z instead of x*z^2), which coincidentally gave the right answer at (1,1,1).]

Evaluate the line integral I = integral_C F . dr where F = (y^2 z, 2xyz + 1, xy^2) and C is the path parametrised by r(t) = (t, t^2, t^3) for t from 0 to 1.

(a) Compute the integral directly by substituting the parametrisation.
(b) Determine whether F is conservative. If it is, find the scalar potential phi and verify your answer to (a) using phi.
(c) If instead the path were the straight line from (0,0,0) to (1,1,1), would the integral change? Justify your answer carefully -- do not assume the answer; check the conditions.

## Student Answer
a) 2

b) Curl(F) = 0; therefore F is conservative

Finding F's potential function f = xy^2z + y

Line integral = f(end) - f(start) = f(1, 1, 1) - f(0, 0, 0) = 2

Therefore the answer to (a) is verified.

c) Since F is a conservative field, the path we take to compute the line integral from (0, 0, 0) to (1, 1, 1) doesn't affect the result (as we are just navigating through a potential field).

Therefore, the value of the integral would still be 2 if we took another path.

## Model Answer
(a) Substitute r(t)=(t,t^2,t^3), so r'(t)=(1,2t,3t^2). Then F(r(t))=(t^4 * t^3, 2t * t^2 * t^3 + 1, t * t^4) = (t^7, 2t^6+1, t^5). The dot product F.r' = t^7 + (2t^6+1)(2t) + t^5(3t^2) = t^7 + 4t^7 + 2t + 3t^7 = 8t^7 + 2t. Integrating from 0 to 1: [t^8 + t^2] = 1 + 1 = 2.

(b) Compute curl F: (dF3/dy - dF2/dz, dF1/dz - dF3/dx, dF2/dx - dF1/dy) = (2xy - 2xy, y^2 - y^2, 2yz - 2yz) = (0,0,0). So F is conservative. To find phi: integrate dF/dx = y^2 z to get phi = xy^2 z + g(y,z). Then d(phi)/dy = 2xyz + g_y = 2xyz + 1, so g_y = 1, giving g = y + h(z). Then d(phi)/dz = xy^2 + h'(z) = xy^2, so h = const. Therefore phi = xy^2 z + y. Verify: phi(1,1,1) - phi(0,0,0) = 2 - 0 = 2. Confirmed.

(c) Since curl F = 0 everywhere on R^3 (which is simply connected), F is conservative and the line integral depends only on the endpoints. The integral along the straight line from (0,0,0) to (1,1,1) would also equal 2.

## Result: PARTIAL

**Score**: 0.7

## Feedback
All three final answers are correct -- well done, especially on the potential function phi = xy^2z + y, which was the weak point last time. However, part (a) asks you to "compute the integral directly by substituting the parametrisation" and you only wrote the answer "2" with no working. In an exam, you'd lose most of the marks for that part. Similarly, for (b) you stated curl(F) = 0 without showing any of the partial derivative computations. Part (c) has a good explanation of path independence. For next time: always show your working, even if you computed it mentally or on scratch paper. The examiner needs to see the parametrisation substitution, the dot product, and the integration steps.
