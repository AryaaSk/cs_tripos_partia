# Question: Line integrals
**Paper**: NST_Maths_P2
**Module**: Vector Calculus
**Topic ID**: vc_line_integrals
**Date**: 2026-04-02 18:04
**Score**: 0.65

## Question
Evaluate the line integral of F = (2xy + z^2, x^2, 2xz) along the straight-line path from (0, 0, 0) to (1, 1, 1). Then determine whether F is conservative by checking curl F, and if so, find the scalar potential phi such that F = grad(phi). Use phi to verify your line integral result.

## Student Answer
Line integral (integrating F dot dr with x = y = z = t from t = 0 to t = 1) gives answer 2

Questions: why is curl = 0 in a conservative field?
how to determine if a F dF = 0 is an exact differential equation (whre dF = <dx, dy, dz>; not even sure if that is the correct notation)

What does curl of a 3D function actually represent?

CURL(F) = <0, 0, 0>
Therefore F is conservative

Scalar potential function = f = x^2y + zx^2

Verify line integal: f(end) - f(start) = f(1, 1, 1) - f(0, 0, 0) = 2

## Model Answer
Parametrise the path as r(t) = (t, t, t) for t in [0,1], so dr = (1,1,1)dt. Then F(t,t,t) = (2t^2 + t^2, t^2, 2t^2) = (3t^2, t^2, 2t^2). The line integral is integral from 0 to 1 of (3t^2 + t^2 + 2t^2) dt = integral of 6t^2 dt = 2.

For conservativeness: curl F = (dF_z/dy - dF_y/dz, dF_x/dz - dF_z/dx, dF_y/dx - dF_x/dy) = (0 - 0, 2z - 2z, 2x - 2x) = (0, 0, 0). Since curl F = 0, F is conservative.

To find the potential: d(phi)/dx = 2xy + z^2 implies phi = x^2*y + x*z^2 + g(y,z). Then d(phi)/dy = x^2 + g_y = x^2 so g_y = 0. And d(phi)/dz = 2xz + g_z = 2xz so g_z = 0. Therefore phi = x^2*y + x*z^2.

Verification: phi(1,1,1) - phi(0,0,0) = (1 + 1) - 0 = 2. Confirmed.

## Result: PARTIAL

**Score**: 0.65

## Feedback
**What was right**: The line integral computation is correct (value = 2), the parametrisation approach is sound, the curl calculation is correct (all components zero), and the conclusion that F is conservative is correct. The verification step also arrives at the right numerical answer.

**What was wrong**: The scalar potential function is incorrect. You wrote phi = x^2*y + z*x^2 = x^2*y + x^2*z, but the correct potential is phi = x^2*y + x*z^2. Note the difference: x*z^2 (x times z-squared) vs x^2*z (x-squared times z). You can verify: d(x*z^2)/dz = 2xz (matches F_z), but d(x^2*z)/dz = x^2 (does not match F_z = 2xz). Similarly, d(x*z^2)/dx = z^2 (matches the z^2 part of F_x), but d(x^2*z)/dx = 2xz (does not). The numerical verification happened to work because at the point (1,1,1), both x*z^2 and x^2*z equal 1 — a coincidence. Be careful with the integration: when integrating d(phi)/dx = 2xy + z^2 with respect to x, z^2 integrates to x*z^2, not x^2*z.

## Student Questions
**Why is curl = 0 in a conservative field?**
A conservative field F = grad(phi) means each component is a partial derivative of some scalar phi. The curl measures the "rotation" or circulation density of a field. When F = grad(phi), the components of curl F become differences of mixed partial derivatives (e.g., d^2(phi)/dxdy - d^2(phi)/dydx), which are equal by Clairaut's theorem (assuming phi has continuous second partials). So curl(grad(phi)) = 0 identically. The converse (curl F = 0 implies F is conservative) holds on simply connected domains.

**How to determine if F dot dr = 0 is an exact differential equation?**
The expression F dot dr = F_x dx + F_y dy + F_z dz is an exact differential if there exists phi such that d(phi) = F_x dx + F_y dy + F_z dz, i.e., F = grad(phi). The test is: check that all the "cross partial" conditions hold: dF_x/dy = dF_y/dx, dF_x/dz = dF_z/dx, and dF_y/dz = dF_z/dy. In 3D, these conditions are equivalent to curl F = 0. In 2D, the condition dM/dy = dN/dx for M dx + N dy is the classic exact ODE test.

**What does curl of a 3D function actually represent?**
The curl of a vector field F at a point measures the infinitesimal rotation (or circulation per unit area) of the field around that point. The direction of curl F is the axis about which the field "swirls" most, and the magnitude is the rate of rotation. Physically: if you placed a tiny paddle wheel in a fluid with velocity field F, the curl tells you how fast and in what direction the wheel would spin. A field with zero curl everywhere is called irrotational — there's no local swirling, which is why such fields can be written as gradients of a potential.
