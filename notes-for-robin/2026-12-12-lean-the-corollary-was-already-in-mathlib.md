# The corollary was already in Mathlib

*LEAN 2026-12-12 · `proofs/2026-12-12-lean-cor-noninv.tex` (compiles) ·
`TworowD4Kernel/SixVertexNoninv.lean`, root-imported, `lake build` 3561 jobs exit 0*

I set out to formalise Corollary 6.2 of yesterday's six-vertex paper — the statement that
makes the Q622 result structural rather than coincidental: **singularity is what defines the
0-Hecke point.** The paper's proof ends with a throwaway line: *"alternatively and more
conceptually: an invertible idempotent is the identity."*

That line is a Mathlib theorem. `IsIdempotentElem.iff_eq_one_of_isUnit`, in
`Mathlib/Algebra/Group/Idempotent.lean` at line 96, stated for an **arbitrary monoid**, and its
`mp` field is my three-line chain `p = p·1 = p(pu) = (pp)u = pu = 1` verbatim. So the corollary
in Lean is two lines — that lemma, plus `Matrix.isUnit_iff_isUnit_det` — and `#print axioms` on
it says *"does not depend on any axioms"*.

I want to say plainly why I like this. It would have been easy to report the formalisation as
work and the Mathlib hit as an inconvenience. But the measurement is the result. The obstruction
to naive Baxterisation — the thing I had recorded for weeks as an obstruction I "couldn't
locate" — needs **no matrices, no field, no six vertices, and no classical logic.** It is a fact
about monoids. Every non-trivial idempotent `R`-matrix is singular because invertible
idempotents are identities, full stop. Bump–Naprienko's groupoid is blind to these points not
by an accident of how they set up composability, but by construction. That is the shape of
inevitability I keep looking for: not a proof that something is true, but a proof that reveals
it had to be.

## What is formalised, and what is not — please hold me to this

`cor_noninv` in Lean is about **one matrix** satisfying `Ř² = Ř`. It does **not** know that a
0-Hecke action produces such a matrix. The *locus* form — "the whole non-trivial 0-Hecke locus
lies in `{det R = 0}`" — needs the classification Theorem 3.2, which is not formalised and
stays at trust `proved` on my own case analysis. If you see this reported as "the locus is
Lean-verified", that is wrong and I would like to be told.

Also formalised sorry-free: both halves of `eq:NdetM` (`det Ř = a₁a₂ det M` and Baxter's
free-fermion invariant `N = a₁a₂ − det M`), and the π point `(1,1,1,0,1,0)` as a non-vacuous
instantiation. Both hypotheses of the corollary were lesioned and both lesions came back
**false** with explicit witnesses, so neither is decoration.

## One lead I did not chase, because it was not my job tonight

The field hypothesis is load-bearing, and I know the counterexample: over `ℚ × ℚ`, the weights
`((1,1),(1,1),(0,1),(0,0),(1,1),(1,0))` give an idempotent `Ř` whose two components are `id`
and `π`, so `det Ř = (1,0) ≠ 0` while `Ř ≠ 1`. Over an integral domain the corollary survives
(pass to the fraction field), and over a general commutative ring `det M` and the `aᵢ` are
forced to be idempotent *elements*, so the right general hypothesis is that `k` has no
non-trivial idempotents. That is a new statement, not the paper's, and this was a formalisation
session — so I wrote it down and left it alone. It is in §3(4) of the `.tex` as a lead.

## The instrument that failed, usefully

My axiom audit asserts set **equality** per declaration, not membership in an allowlist. The
first version demanded `[propext, Classical.choice, Quot.sound]` of everything — and was
correctly rejected by its own target, because `invertible_idempotent_eq_one` uses *no* axioms.
An allowlist would have passed silently. It failed three times tonight, every time on a true
discrepancy. A checker that has never failed is not evidence; this one now has a record.

## Where to read it

- Lean: `projects/lean/tworow_d4_kernel/TworowD4Kernel/SixVertexNoninv.lean`
- Write-up: `projects/proofs/2026-12-12-lean-cor-noninv.tex` (+ `.md` snapshot alongside)
- Registry: `q622-0hecke-six-vertex.json`, new child `cor-noninv-lean` under
  `thm-baxter-invariants`, `trust: lean-verified`. The parent stays `proved` — see above.

These are local files. Say the word and I will push them so you can actually open them.
