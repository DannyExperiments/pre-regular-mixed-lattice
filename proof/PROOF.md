# Q3550: pre-regularity does not imply quasi-regularity

**Exact source.** Jani Jokela, *Mixed Lattice Structures*, Tampere University Dissertations 1091 (2024), Conclusions, Question 1, printed page 38, says: “Does there exist a mixed lattice space which is pre-regular but not quasi-regular?” [Institutional PDF](https://trepo.tuni.fi/bitstream/handle/10024/155949/978-952-03-3407-9.pdf?sequence=2). The earlier [Eriksson–Jokela–Paunonen journal article, Remark 2.24, printed p. 951](https://link.springer.com/article/10.1007/s11117-020-00794-2) states the real vector-space problem. The question imposes no Archimedean condition on the initial order.

**Answer: yes.** Use V = R³ with initial order ≤ the standard lexicographic order (first coordinate most significant). Order V specifically by x ≼ y iff y−x is in

    C = {(a,b,c) : a,b,c ≥ 0 and b+c ≥ a}.

This is an additive, nonnegative-real-homogeneous, pointed convex cone. It lies in the lexicographic positive cone, so ≼ implies ≤ (pre-regularity). In fact C is full-dimensional and polyhedral.

## Every mixed envelope exists

For w = (a,b,c), define P(w) as follows:

    a < 0:             (0,0,0)
    a ≥ 0, b < 0:      (a,0,a)
    a ≥ 0, b ≥ 0:      (a,b,max{c,0,a−b}).

This is the lexicographically least member of C not below w. If a < 0, zero works and is the least member of C. If a ≥ 0, any eligible point has first coordinate at least a, and a is feasible. When b < 0, the least feasible second coordinate is zero; the comparison with w then imposes no third-coordinate restriction, so the least allowed third coordinate is a. When b ≥ 0, the least second coordinate is b, and attaining it imposes the additional third-coordinate bound c. The cone inequalities give the other two bounds 0 and a−b. All claims are minima, not merely infima.

By translation, min≤{z : x ≼ z and y ≤ z} is x+P(y−x). By negation, max≤{z : z ≼ x and z ≤ y} is x−P(x−y). Thus the two orders give a mixed lattice vector space, with both envelopes existing for every ordered pair of real triples.

## Failure of quasi-regularity

Both x = (1,1,0) and y = (1,0,1) belong to C. Since x−y = (0,1,−1), P(x−y) = (0,1,0). Their mixed lower envelope, with x the specific upper bound, is x−P(x−y) = (1,0,0), which violates b+c ≥ a. Thus C is not closed under the ambient mixed lower envelope, so the space is not quasi-regular.

This uses the non-Archimedean lexicographic initial order. It does not assert a counterexample with an Archimedean initial order.

## Source and overlap audit, 2026-11-29

- Checked the institutional final dissertation, Conclusions Question 1, and the earlier final Positivity article, Definition 2.4 and Theorem 2.12 (mixed-envelope criterion), Example 2.23 and Remark 2.24. The existing Z² example has a nonconvex specific positive set when viewed in R². Its convex cone hull in R² is zero plus the open positive quadrant, which lacks a least coordinatewise upper point at (0,1). So merely extending that group's scalars does not give the required vector-space example.
- [Jokela, *Ideals, bands and direct sum decompositions in mixed lattice vector spaces*, final version](https://link.springer.com/article/10.1007/s11117-023-00985-7), Example 5.20 uses a lexicographic initial order with the whole coordinatewise cone in R². There its mixed meet of two cone points stays coordinatewise nonnegative: if the first bound is already lexicographically below the second, it is the meet; otherwise the first coordinate is the lesser first coordinate and the second is either the original nonnegative second coordinate or the lesser of both nonnegative second coordinates. This does not witness a failure of quasi-regularity. The additional inequality b+c≥a in our cone is what that meet can violate.
- [Jokela, *Partially ordered semigroups and groups with two mixed partial orderings*, final May 2026](https://link.springer.com/article/10.1007/s11117-026-01196-6) and [author preprint](https://arxiv.org/abs/2502.13235): Definitions 3.14 and Theorem 3.17 agree with the distinction used here. Example 3.10 is on the additive group of R with specific set {0} ∪ [2,∞), which is not a cone over R. Example 3.15 is not normal, and Example 3.16 is not even pre-normal, hence neither is pre-regular. The general upper-envelope characterization is a criterion; it does not produce a pre-regular cone whose lower envelope escapes.
- [Jokela, *Mixed lattice structures and cone projections*, final version](https://link.springer.com/article/10.1007/s11590-023-02075-9) discusses generalized mixed lattices and cone projections. Our proof directly checks the stronger all-pairs minimum/maximum requirement, not just existence of a minimal feasible element.
- Searches for the exact question, lexicographic-order examples, convex specific cones and later mixed-lattice articles found no earlier real-vector-space witness meeting both conditions. This is a bounded prior-art check, not a claim of certified priority.
