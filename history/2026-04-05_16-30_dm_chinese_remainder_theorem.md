# Question: Chinese Remainder Theorem
**Paper**: P2
**Module**: Discrete Mathematics
**Topic ID**: dm_chinese_remainder_theorem
**Date**: 2026-04-05 16:30
**Score**: 0.85

## Question
State the Chinese Remainder Theorem. Given the system x ≡ 2 (mod 3) and x ≡ 5 (mod 7), find x. In your solution, explain why the coprimality condition on the moduli is essential — what goes wrong if the moduli share a common factor?

## Student Answer
[Image: /Users/aryaask/Downloads/Working 3.pdf, pages 1-4]
<extracted content>
**Statement of CRT:**
Consider the system x ≡ X_i mod p_i for 1 ≤ i ≤ n. If all p_i are pairwise coprime (i.e. ∀ 1 ≤ i,j ≤ n, i ≠ j, gcd(p_i, p_j) = 1), then a unique solution to x exists in the modulo class p1·p2·p3...pn.

**Proof of uniqueness:**
Assume there exist two solutions x0 and x1 to the congruence relationships, with x0 ≢ x1 mod p1p2...pn. Then x1 - x0 ≡ 0 mod p_m for all 1 ≤ m ≤ n, i.e. x1 - x0 ≡ 0 mod p1, x1 - x0 ≡ 0 mod p2, ..., x1 - x0 ≡ 0 mod pn.

Key lemma: if y ≡ 0 mod a and y ≡ 0 mod b with gcd(a,b) = 1, RTP: y ≡ 0 mod ab.
Proof: y = k1·a = k2·b. So k1 = k2·b/a. Since gcd(a,b) = 1, k2/a = z ∈ Z, so k2 = az. Therefore y = z(ab), y ≡ 0 mod ab.

Applying inductively: x1 - x0 ≡ 0 mod p1p2, then mod p1p2p3, ..., then mod p1p2...pn.

Since p_i does not share any factors (apart from 1) with any product combinations of other elements from the set, contradiction as we assumed x0 ≢ x1 mod p1...pn. Therefore x is uniquely defined in Z_{p1...pn}.

**Solving the question:**
x ≡ 2 mod 3, x ≡ 5 mod 7. Via CRT, unique solution mod 3·7 = 21.
x - 2 = 3m, x - 5 = 7n. Subtracting: 3 = 3m - 7n.
m = 8, n = 3 solves this (24 - 21 = 3).
∴ x = 2 + 3(8) = 26 ≡ 5 mod 21. ✓

**Coprimality:**
If gcd(a,b) ≠ 1, then we cannot conclude k2/a is an integer (as a may share some factors with b), so the uniqueness proof breaks down.

**Questions:** "Standardised method to solve CRT systems?"
</extracted content>

## Model Answer
**CRT**: Given pairwise coprime moduli m1, ..., mk, the system x ≡ a_i (mod m_i) has a unique solution modulo M = m1·m2·...·mk.

**Solution**: x ≡ 2 (mod 3), x ≡ 5 (mod 7). gcd(3,7) = 1, so unique solution mod 21. From x = 2 + 3m: substitute into second: 2 + 3m ≡ 5 (mod 7) → 3m ≡ 3 (mod 7) → m ≡ 1 (mod 7) (since 3⁻¹ ≡ 5 mod 7). So m = 1, x = 2 + 3 = 5. **x ≡ 5 (mod 21)**.

**Coprimality**: Without coprimality, solutions may not exist at all. E.g., x ≡ 1 (mod 4) and x ≡ 0 (mod 6): x must be odd (from first) and even (from second) — no solution exists. The proof breaks because when gcd(a,b) ≠ 1, a | k₂b does not imply a | k₂.

## Result: CORRECT

**Score**: 0.85

## Feedback
Excellent work. The CRT statement is precise — pairwise coprime condition, unique solution mod the product. The uniqueness proof is complete: you proved the key lemma (y ≡ 0 mod a and mod b with gcd(a,b)=1 ⟹ y ≡ 0 mod ab) and applied it inductively. The specific solution x ≡ 5 mod 21 is correct. The coprimality explanation correctly identifies where the proof breaks (can't conclude k2/a is an integer).

Minor points: (1) You proved uniqueness but not existence — a complete proof would construct a solution (e.g., using the standard formula with M_i = M/m_i and their inverses). (2) The coprimality explanation would be stronger with a concrete counterexample showing no solution exists (e.g., x ≡ 1 mod 4, x ≡ 0 mod 6). (3) Finding m=8, n=3 by inspection works but isn't systematic.

## Student Questions
> Standardised method to solve CRT systems?

Yes — the standard constructive method: Let M = m1·m2·...·mk. For each i, let M_i = M/m_i. Find y_i such that M_i·y_i ≡ 1 (mod m_i) using the extended Euclidean algorithm. Then x = Σ a_i·M_i·y_i (mod M).

For your example: M = 21, M1 = 7, M2 = 3. Find y1: 7y1 ≡ 1 mod 3 → y1 = 1. Find y2: 3y2 ≡ 1 mod 7 → y2 = 5. Then x = 2·7·1 + 5·3·5 = 14 + 75 = 89 ≡ 5 mod 21.
