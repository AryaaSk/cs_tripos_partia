# Question: Karnaugh maps
**Paper**: P2
**Module**: Digital Electronics
**Topic ID**: de_karnaugh_maps
**Date**: 2026-04-03 11:26
**Score**: 0.85

## Question
A Boolean function f(A,B,C,D) has the following minterms: f = sum(0, 2, 5, 7, 8, 10, 13, 15).

(a) Draw a 4-variable Karnaugh map and enter the 1s for this function.
(b) Find the minimal sum-of-products (SOP) expression by identifying all prime implicants and selecting a minimal cover.
(c) Is the minimal SOP expression unique for this function, or are there multiple equally minimal solutions? Justify your answer.

## Student Answer
a) Using AB top row, CD on side, ordering 00, 01, 11, 10 on both top and side
1001
0110
0110
1001

b) By drawing 2 boxes: 1 in the center and 1 wrapping all the corners, we get f = BD + not(B)not(D)

c) The SOP expression is uniquely minimal as there is no other way to draw only 2 boxes on the Karnaugh map and collect all the 1s (minterms).

## Model Answer
(a) The 4-variable K-map with AB on columns and CD on rows (Gray code order 00, 01, 11, 10):

```
        AB=00  AB=01  AB=11  AB=10
CD=00 |  1   |  0   |  0   |  1   |
CD=01 |  0   |  1   |  1   |  0   |
CD=11 |  0   |  1   |  1   |  0   |
CD=10 |  1   |  0   |  0   |  1   |
```

(b) There are exactly two prime implicants:
- The centre 2×2 block (where B=1, D=1): **BD**
- The four corners wrapping around (where B=0, D=0): **B'D'**

Both are essential (each covers minterms not covered by the other). The minimal SOP is: **f = BD + B'D'** (equivalently, f = B XNOR D).

(c) The minimal SOP is unique. Both prime implicants are essential — every minterm is covered by exactly one of them, so neither can be removed and no alternative groupings of the same size exist.

## Result: CORRECT

**Score**: 0.85

## Feedback
**What was right:** The K-map is correctly filled in with all 8 minterms placed accurately. The two prime implicants (BD and B'D') are correctly identified, and the minimal SOP expression is correct. The uniqueness argument is also correct in conclusion.

**Areas for improvement:** The answer could be strengthened by explicitly naming the prime implicants and stating that both are *essential* prime implicants (each covers minterms the other doesn't). The justification for uniqueness in part (c) could be more rigorous — rather than just saying "no other way to draw 2 boxes," explain that every minterm belongs to exactly one essential prime implicant, making both indispensable. Also note that f = BD + B'D' is equivalent to B XNOR D, which shows deeper understanding.
