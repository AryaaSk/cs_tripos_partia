# Question: Eigenvalues and eigenvectors
**Paper**: NST_Maths_P1
**Module**: Linear Algebra
**Topic ID**: la_eigenvalues_eigenvectors
**Date**: 2026-04-02 17:37
**Score**: 0.65

## Question
Let A = [[3, 1], [0, 2]] (a 2x2 matrix with rows [3,1] and [0,2]).

1. Find the eigenvalues of A.
2. For each eigenvalue, find a corresponding eigenvector.
3. Is A diagonalisable? If so, write A = PDP^{-1}, stating P and D.

## Student Answer
1) Eigenvalues are lambda = 2, 3

2) Eigenvectors in order are (-1, 1) and (1, 0) (both can be arbitarily scaled)

3) P-1 = [[0, -1], [1, 1]; P = [[1, 1], [-1, 0]; D = [[2, 0], [0, 3]

I'm actually not too sure how diagonalisation works, please can you explain it to me; how do we know if a matrix is diagonalisable, and what does it help us do?

My general intuition is that we can define A's transformation using solely the eigenvector and eigenvalue pairs, so when we diagonalise we first map i and j hat to the eigenvectors, then scale as per the eigenvalues, then rotate back.

Ohhh I think I get it; we map the eigenvectors to the i and j hat, then scale, and then map them back. This makes sense why P-1 is applied first

## Model Answer
1. **Eigenvalues**: The characteristic equation is det(A - λI) = (3-λ)(2-λ) = 0, giving λ₁ = 2 and λ₂ = 3.

2. **Eigenvectors**: For λ=2: (A-2I)v = [[1,1],[0,0]]v = 0, so v₁ = (-1, 1). For λ=3: (A-3I)v = [[0,1],[0,-1]]v = 0, so v₂ = (1, 0).

3. **Diagonalisation**: A is diagonalisable because it has 2 linearly independent eigenvectors (a 2×2 matrix with 2 distinct eigenvalues always is). We write A = PDP⁻¹ where P has eigenvectors as columns (matching the order of eigenvalues in D): P = [[-1, 1], [1, 0]], D = [[2, 0], [0, 3]], and P⁻¹ = [[0, 1], [1, 1]]. Verification: PDP⁻¹ = [[-1,1],[1,0]] · [[2,0],[0,3]] · [[0,1],[1,1]] = [[3,1],[0,2]] = A. ✓

## Result: PARTIAL

**Score**: 0.65

## Feedback
**What was right**: Eigenvalues (λ=2, 3) are correct. Eigenvectors (-1,1) and (1,0) are correct and correctly matched to their eigenvalues. You correctly identified that A is diagonalisable and stated D correctly.

**What was wrong**: The matrices P and P⁻¹ are incorrect. When you write A = PDP⁻¹, the columns of P must be the eigenvectors in the same order as the eigenvalues appear in D. So P = [[-1, 1], [1, 0]] (first column is the eigenvector for λ=2, second for λ=3). Your P = [[1,1],[-1,0]] does not satisfy PDP⁻¹ = A. Also note several missing closing brackets in your matrix notation.

**What to review**: Practice the mechanical steps of assembling P from eigenvectors. Remember: column i of P = eigenvector for the i-th diagonal entry of D. Then compute P⁻¹ using the 2×2 inverse formula: for [[a,b],[c,d]], P⁻¹ = (1/(ad-bc))[[d,-b],[-c,a]]. Always verify by checking PDP⁻¹ = A.

## Student Questions
**"How do we know if a matrix is diagonalisable?"**
A matrix is diagonalisable if and only if it has n linearly independent eigenvectors (where n is the matrix size). A sufficient (but not necessary) condition is having n distinct eigenvalues — this guarantees n independent eigenvectors. When eigenvalues are repeated, you need to check whether the eigenspace for each repeated eigenvalue has enough independent eigenvectors (geometric multiplicity = algebraic multiplicity).

**"What does diagonalisation help us do?"**
Diagonalisation makes matrix powers trivial: A^k = PD^kP⁻¹, and D^k just raises each diagonal entry to the k-th power. It also helps with matrix exponentials, solving systems of differential equations, and understanding the geometric action of a linear map.

**"How does the decomposition work intuitively?"**
Your intuition is exactly right! P⁻¹ changes basis from the standard basis to the eigenvector basis. In that basis, A acts as pure scaling along each axis (that's D). Then P converts back to the standard basis. So A = PDP⁻¹ reads right-to-left as: change to eigenbasis → scale by eigenvalues → change back. This is why P⁻¹ is applied first (to the right of D).
