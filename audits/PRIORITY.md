# Q3550 / #106 — pre-regular mixed lattice vector spaces

**Assessment.** High confidence in the question match. Moderate confidence in novelty after a bounded primary-source search.

```text
specific cone C = nonnegative triples with b+c ≥ a
(1,1,0), (1,0,1) ∈ C -- mixed lower envelope --> (1,0,0) ∉ C
initial order: standard lexicographic order
```

Jokela's 2024 thesis, Conclusions Question 1, asks for a mixed lattice space which is pre-regular and fails quasi-regularity. Eriksson–Jokela–Paunonen, Remark 2.24, pose the question explicitly for real vector spaces. Their preceding Example 2.23 is on the additive group $\mathbb{Z}^2$ and its specific positive set does not extend by taking the convex cone hull to a real mixed lattice with the same coordinatewise initial order. In that hull the point $(0,1)$ lacks a least feasible point above it. [Dissertation](https://trepo.tuni.fi/bitstream/10024/155949/2/978-952-03-3407-9.pdf), [Remark 2.24](https://link.springer.com/article/10.1007/s11117-020-00794-2)

The closest real vector-space example found is Jokela's 2023 Example 5.20. It uses the lexicographic initial order and the nonnegative orthant as specific cone in dimension two. Its mixed lower envelope for cone points remains in the orthant. The packet imposes the additional inequality $b+c\ge a$ and exhibits the explicit failure of cone closure. It provides a lexicographic minimum for every input, which is the required envelope and respects the real vector-space operations. The initial order is non-Archimedean, allowed in the original question. [Example 5.20](https://link.springer.com/article/10.1007/s11117-023-00985-7)

Jokela's 2026 semigroup and group paper uses the group of reals with positive set $\{0\}\cup[2,\infty)$ in Example 3.10, which lacks positive scalar homogeneity. Its other examples of relaxed order compatibility fall below pre-regularity. A terminology check found Jokela's earlier thesis already asking the same vector-space question with the expression “almost regular.” Searches using both terms produced no earlier matching real-cone witness. [2026 paper, Examples 3.10 and 3.15–3.16](https://link.springer.com/article/10.1007/s11117-026-01196-6), [Earlier thesis, Chapter 8](https://trepo.tuni.fi/bitstream/handle/123456789/25618/Jokela.pdf?sequence=4)
