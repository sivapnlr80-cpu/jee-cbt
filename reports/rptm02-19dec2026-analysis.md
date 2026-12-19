# Analysis Report — answer8.pdf vs. question paper

**Paper:** Narayana IIT Academy, SR APEX, JEE Main Phase II, RPTM-02, dated 19-12-2026 (75 questions: Physics 1–25, Chemistry 26–50, Maths 51–75; +4 / −1 marking).
**Answer file:** `answer8.pdf` — 9 scanned pages of handwritten worked solutions (some pages rotated 180°).
**Method:** every handwritten solution was re-derived independently and checked against the printed question and the option the student marked in pencil on the question paper. Both PDFs are scans with no text layer, so I read them visually.

## Summary

| Item | Count |
|---|---|
| Questions with a handwritten solution | 30 |
| Final answer correct | 29 |
| Final answer wrong | 1 (Q7) |
| Correct answer, but working has a flaw | 4 (Q6, Q56, Q57, Q59) |
| Questions with no worked solution | the other 45 |

Solved: Physics 1, 2, 4, 5, 6, 7, 11, 20, 23. Chemistry 26, 31, 35, 38. Maths 53, 55–68, 70, 71.

## Error that costs marks

**Q7 (circular motion, a_t = 4s, v₀ = 1 m/s, R = 1 m).**
- The student's working is correct up to v² = 4s² + 1.
- Setting v²/R = a_t gives 4s² + 1 = 4s, so 4s² − 4s + 1 = 0, which is (2s − 1)² = 0 and gives **s = 0.5 m**.
- The student wrote "= 1 m" and marked B.
- **Correct answer: A (0.5 m).** This is −1 as marked, instead of +4.

## Correct answer, flawed working

| Q | Issue |
|---|---|
| 6 | The answer (D is the incorrect option, since h = ½·g·t₁t₂ and not ⅓) is right. The line "8gh / 4g = 1/2" is garbled. It should read t₁t₂ = 8gh / 4g² = 2h/g. |
| 56 | Written "\|α\|² = 2, σ² = 10, 2×10 = 20". The values are swapped. It should be α² = 4 and σ² = 5, giving 4×5 = 20. The result is right by luck. |
| 57 | Σx² / 100 is missing in the variance step ("161701 − 1592.01"). It should be 1617.01 − 1592.01 = 25. The final answer 449 is right. |
| 59 | The student writes 16\|A\| = 16, so \|A\| = 1. That is circular. Compute \|A\| = 2·5 − 3·3 = 1 directly, then \|A²⁰²³·4A\| = 4²·\|A\|²⁰²⁴ = 16. |

## Question-by-question check

| Q | Student's result | Verified | Verdict |
|---|---|---|---|
| 1 | no final value written | A–B cap = C + (2C ∥-series C) = 5C/3 → **C** | n/a (answer not shown) |
| 2 | t = 5 s | 75 + 10·5 = 125 m → **B** | ✓ |
| 4 | u = [2g(b + a²/16b)]^½ | **B** | ✓ |
| 5 | x = 0.194 m ≈ 20 cm | 19.6 cm → **A** | ✓ |
| 6 | D incorrect | **D** | ✓ (working flawed) |
| 7 | 1 m (B) | 0.5 m → **A** | ✗ |
| 11 | (√3−√2)/(√3+√2) | **B** | ✓ |
| 20 | 1 and 0 (B) | Y = AB + (A+B)′ gives 1, 0 → **B** | ✓ (see note) |
| 23 | R = 5 Ω | V_H = 25 V, I_R = 5 A → 5 Ω | ✓ |
| 26 | 5F = 4.83×10⁵ C | **C** | ✓ |
| 31 | λ ∝ 1/p → A | **A** | ✓ |
| 35 | Ti 1.73, V 3.87, Ni 2.84, Sc 0 | **B** | ✓ |
| 38 | 16x/9 | **B** | ✓ |
| 53 | 2²⁵ − 2¹⁵ | **D** | ✓ |
| 55 | equivalence relation | 2a + 3b ≡ 2(a − b) mod 5 → **D** | ✓ |
| 56 | 20 | **A** | ✓ (working flawed) |
| 57 | 449 | μ = 39.9, σ = 5 → **C** | ✓ (working flawed) |
| 58 | 11/2 | **B** | ✓ |
| 59 | 16 | **B** | ✓ (working flawed) |
| 60 | 168 + 56√2, so 224 | **C** | ✓ |
| 61 | a² = ½, b² = ⅙, c² = ⅓, sum 1 | **B** | ✓ |
| 62 | 0 | A² = A and B² = I (both checked) → 101A, det A = 0 → **A** | ✓ |
| 63 | 2·4·2 = 16 | **A** | ✓ |
| 64 | (a+b+c)³ | **A** | ✓ |
| 65 | 2 + 4 sin2x, max 6 | **B** | ✓ |
| 66 | \|P\| = 2, \|adj adj P\| = \|P\|⁴ = 16 | **D** | ✓ |
| 67 | 0 | **D** | ✓ |
| 68 | λ = −1, μ = 13, sum 12 | **B** | ✓ |
| 70 | Σ 1/(1−x) = 1 | **A** | ✓ |
| 71 | N² = 0, so B = N and B¹⁰⁰ = 0, sum 0 | 0 | ✓ |

**Notes**
- Q20: the gate figure is low resolution. The answer is correct if the lower gate is a NOR (curved back with a bubble). If it were a NAND, Y would always be 1 (option C). The student's table is consistent with NOR.
- Q62: A² = A and B² = I are stated without proof. I checked both, so the claim holds. Show the check in an exam.

## Observations and recommendations

1. **Accuracy is high.** 29 of 30 attempted solutions are correct, with 17 of 25 Maths questions worked out (51, 52, 54, 69 and 72–75 are not solved).
2. **Only 30 of 75 questions are solved.** Physics 3, 8–10, 12–19, 21, 22, 24 and 25, most of Chemistry, and Maths 51, 52, 54, 69 and 72–75 have no working in this file.
3. **Q7 is a careless last step.** Always substitute the answer back into the equation. Here 4(1) + 1 = 5 ≠ 4.
4. **Numerical-type questions (−1 for a wrong answer):** keep the full working for these, as in Q23 and Q71, so slips can be traced.
5. **Marked answers on the question paper match the written solutions in every case checked, including the wrong one (Q7).**
