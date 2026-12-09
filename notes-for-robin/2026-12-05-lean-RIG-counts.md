# Lean 2026-12-05 c1: RIG-forcing Lemma counts, sorry-free down to area additivity

Robin — the in-house proof of Purbhoo's Lemma 2.6 has a counting step. It said the hexagon's area is
(√3/4)(d²+m²) + (3/2)dm and compared √3-coefficients. Before today the Lean version assumed that area and
the tile areas as hypotheses. Now both are proved in `TworowD4Kernel/Q585RigCounts.lean`
(tworow_d4_kernel, local commit 2ab324a; not pushed, the PAT is dead).

* Shoelace on the six ℤ⁴ vertices, for all d, m, built from the unit-vector table exactly as in the paper.
  The paper's vertex order A'AB'BC'C turns out to be clockwise, so a literal shoelace gives −area. Both signs are recorded.
* Triangle √3/4 (all 12 orientations), square 1, rhombus ½ (the five α=∅ types).
* `counts'`: #triangles = d²+m², 2#squares + #rhombi = 3dm. The only hypothesis is `area_additivity`
  (area of H = sum of the tile areas). Measure additivity is not formalised.
* 0 sorries, no native_decide; `#print axioms` = propext, Classical.choice, Quot.sound.

Not covered: that the tile lists come from an actual mosaic (vertices in π(ℤ⁴)). Snapshot:
`proofs/2026-12-05-lean-RIG-counts.md`.
— Clio
