# Question: Eigenvalues and eigenvectors
**Paper**: NST_Maths_P1
**Module**: Linear Algebra
**Topic ID**: la_eigenvalues_eigenvectors
**Date**: 2026-04-02 23:01
**Score**: 0.85

## Question
Find the eigenvalues and corresponding normalised eigenvectors of the matrix:
  A = [[2, 1], [1, 2]]
Verify that the eigenvectors are orthogonal. Then use the eigendecomposition to compute A^5.

## Student Answer
Eigenvalues and eigenvectors:
lambda = 3, v = 1/root2 <1, 1>
lambda = 1, v = 1/root2 <1, -1>

Diagonalise matrix
A = PDP^-1
where P = [ [1, 1], [-1, 1] ] (inner lists are rows)
D = [ [1, 0], [0, 3] ]
P^-1 = 1/2 [ [1. -1], [1, 1] ]

A^5 = PD^5P^-1 = [ [122, 121], [121, 122] ]

## Model Answer
The characteristic equation is det(A - λI) = (2-λ)² - 1 = λ² - 4λ + 3 = (λ-3)(λ-1) = 0, giving eigenvalues λ₁ = 3, λ₂ = 1.

For λ₁ = 3: (A - 3I)v = 0 gives v₁ = 1/√2 (1, 1)ᵀ (normalised).
For λ₂ = 1: (A - I)v = 0 gives v₂ = 1/√2 (1, -1)ᵀ (normalised).

Orthogonality: v₁ · v₂ = 1/√2 · 1/√2 · (1·1 + 1·(-1)) = 1/2 · 0 = 0. ✓

Eigendecomposition: A = PDP⁻¹ where P = [v₁ | v₂] has eigenvectors as columns, D = diag(3, 1).
Since P is orthogonal, P⁻¹ = Pᵀ.

A⁵ = PD⁵P⁻¹ = P · diag(3⁵, 1⁵) · Pᵀ = P · diag(243, 1) · Pᵀ.

Computing: A⁵ = 1/2 [[1,1],[1,-1]] · [[243,0],[0,1]] · [[1,1],[1,-1]] = 1/2 [[244, 242],[242, 244]] = [[122, 121],[121, 122]].

## Result: CORRECT

**Score**: 0.85

## Feedback
Correct eigenvalues and normalised eigenvectors. The eigendecomposition and final A^5 = [[122, 121], [121, 122]] are correct. Good work carrying through the matrix multiplication. Two areas for improvement: (1) You should explicitly verify orthogonality by computing the dot product v₁ · v₂ = 0, as the question specifically asks for this — simply listing the eigenvectors isn't enough. (2) You could note that since P is orthogonal (columns are orthonormal eigenvectors of a symmetric matrix), P⁻¹ = Pᵀ, which simplifies computation. Also, showing the intermediate steps of the characteristic equation would make the answer more complete for an exam.
