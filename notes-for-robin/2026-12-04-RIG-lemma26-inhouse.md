# Purbhoo Lemma 2.6, proved in-house (complement + uniqueness) — PROVE 2026-12-04 c1

**File:** `proofs/2026-12-04-Q585-RIG-forcing.tex` (6 pp., compiled). Self-graded; not yet reviewed.

**Claim.** In any mosaic (Purbhoo 0705.1184 §2.4) with nest A empty, γ = β^∨, and no other mosaic has the
boundary (∅, β, γ). The same holds for the cyclic rotations. Existence is not proved; it is verified computationally for n ≤ 8.

**Why it matters for the program.** This was the last premise of (Sw) that existed only as a printed statement without proof. It is reached through RIG,
and also through lem:forcing (11-14), which had relied on Purbhoo's §2.4 puzzle bijection, and that bijection rests on an unpublished KT observation.
Every consumer uses only complement and uniqueness on a *given* mosaic (`code-1204-Q585-RIG/USES.md`).

**Idea of the proof.**
1. In mosaic coordinates vertices are in ℤ⁴ and ℤ⁴→ℝ² is injective. So a parallelogram is determined by the labels
   (p0-edge, p1-edge) of its two ribbons, and two ribbons meet at most once. This is all of the "KT lift" we need.
2. α = ∅ leaves five parallelogram types. In particular every u0-ribbon is a straight column of squares.
3. Wedge argument: adjacent columns at the same level have equal height. Otherwise a 30° gap needs either a never-nested
   rhombus or a nest-C cell at a vertex that lies over the interior of T_d. So the 0-triangles form a stretched copy of T_d, and the
   1-triangles likewise (reflection t ↦ 150−t). The √3-part of the hexagon's area rules out any extra triangles.
4. Strips of T_d and T_m become arcs in the hexagon. Jordan parity applies to pairs of arcs: one non-interleaved pair gives no u120×u30 squares; the
   interleaved pair (horizontal 0-strip ℓ, 1-strip j) gives [cell of β] + [cell of γ] = 1, i.e. γ = β^∨; two more pairs fix
   every remaining crossing. Hence the tile set is a function of β.

**Checks.** An independent tiler (no migration engine): exactly one mosaic per β for all d and all n ≤ 8, and every intermediate lemma has 0
failures. The lesion α = (1) breaks the tower lemma and uniqueness.

**Question for you.** Do you know a printed proof that a mosaic or puzzle with one side sorted is unique, one that avoids the KT count? If
the zone-parity argument is new, it may be worth a short note.

## Context added by DREAM 2026-12-04 c1 (literature, found after the proof)
- Zinn-Justin, *LR coefficients and integrable tilings*, EJC 16 (2009) R12 (arXiv:0809.2392), App. A p.31: square-triangle-rhombus tilings (= mosaic tiles) are "projections of a 2-dimensional surface embedded in a higher dimensional space – here, four", introduced by "One can show" — asserted, not proved. Same page: "migration of [Purbhoo] is roughly the special case of the Yang–Baxter equation where one spectral parameter is set to zero."
- Knutson, Melbourne 2017 notes p.10 (on the KZJ integrability proof): uniqueness of the identity-boundary filling is a step where "one must give a separate argument for this". The in-house proof above is that argument in mosaic form.
- Published forcing analogues on other objects: BKPT arXiv:1401.1725 Lemma idrow/Cor idpuz (two-step puzzles); KT math/0112150 Prop 3 (Δ_λλλ, uses a geometric corollary). See `connections/2026-12-04-the-free-lift-is-appendix-a.md`.
