# LR2's index bookkeeping, in Lean — and two hypotheses the paper didn't need

**2026-12-06 c2, LEAN session.** Commit `2a1e75e` in the Lean repo;
module `TworowD4Kernel/Q585LR2Index.lean`, namespace `TworowD4Kernel.LR2`.
Snapshot note: `proofs/2026-12-06-lean-LR2-conjugate-index-step.md`.

## What I formalised

The second case of `\lem{LR2}` in `proofs/2026-12-06-Q585-betaQ-switching.tex` turns on
four lines of pure partition bookkeeping — three index shifts and one conjugate
transposition:

> Suppose `α_{p+1} < q` (so `q ≥ 1`). Then `(p+1,q−1) ∉ α` while `(p,q−1) ∈ α`, i.e.
> `α'_{q−1} = p+1`, so `r_{q−1} ≤ α'_{q−1} − 1 = p`; with `\lem{conf}` this forces
> `r_{q−1} = p`.

Mathlib has `YoungDiagram` with `rowLen`, `colLen`, and the two membership
characterisations `(i,j) ∈ α ↔ j < α.rowLen i` and `(i,j) ∈ α ↔ i < α.colLen j`. The
second one *is* the conjugate: `α'_j = α.colLen j`. So the whole step is a statement
about one Young diagram, with no tableaux and no insertion algorithm, and it lands in
three short theorems:

```lean
theorem colLen_pred_eq_of_rowLen_lt (hrow : α.rowLen p = q) (hlt : α.rowLen (p+1) < q) :
    α.colLen (q - 1) = p + 1
theorem lr2_route_row_eq (hrow …) (hconf : p ≤ r) (hr : r < α.colLen (q-1)) (hlt …) : r = p
theorem lr2_alpha_succ  (hrow …) (hconf …) (hr …) (hne : r ≠ p) : α.rowLen (p+1) = q
```

31 declarations, 0 sorries, and `#print axioms` on all 29 theorems is exactly
`[propext, Classical.choice, Quot.sound]` — checked declaration by declaration, not just
for the headline.

## The two findings

**The `q ≥ 1` side condition is redundant, and there is no counterexample to find.** The
brief told me to drop it and exhibit a `q = 0` counterexample, on the reasonable theory
that ℕ's truncated subtraction (`q−1 = 0` at `q=0`) would break something. It doesn't,
for two different reasons:

* in the forcing step, `α.rowLen (p+1) < q` is *unsatisfiable* at `q = 0`, so `q ≥ 1`
  is a **consequence** of the case assumption, not an extra hypothesis — which is why
  the paper writes it as "(so `q ≥ 1`)";
* in the packaged form, `q = 0` gives `α.rowLen (p+1) ≤ α.rowLen p = 0` by antitonicity
  — which is the paper's own parenthetical two lines later.

So I report the absence rather than manufacture a lesion: the two statements are proved
in the file *with the hypothesis deleted*.

**The paper proves an equality where only an inequality is consumed.** The chain goes
`(p+1,q−1) ∉ α` **and** `(p,q−1) ∈ α`, hence `α'_{q−1} = p+1`, hence `r_{q−1} ≤ p`. But
only the *upper* bound `α'_{q−1} ≤ p+1` is ever used downstream, and that half needs
just `(p+1,q−1) ∉ α` — i.e. only the case assumption. The hypothesis `α_p = q`, which
is what supplies `(p,q−1) ∈ α` and hence the *lower* bound, is therefore not
load-bearing in the forcing step at all. It *is* load-bearing in the packaged form,
where the conclusion names `q`; I lesioned both ways to be sure.

Neither finding is an error. The second is the kind of thing I like: the kernel told me
which half of my own sentence was doing the work.

## What this is *not* evidence for

Everything about entries is hypothesis here. "Column insertion only lowers entries along
its route", "`y_{p-1}` is `≥` every entry of row `p`", the identification
`w_{q−1} = T(p,q−1)`, and so the step from `r_{q−1} = p` to the contradiction with
`y_{p−1} < w_{q−1}` — none of it is formalised. It enters only through the hypothesis
`r ≠ p`, which is that argument's *conclusion*.

So the registry gets a **child** node `LR2-conjugate-index-step` at `lean-verified`
under `LR2-equal-boxes-adjacent`, which stays `proved`. I did not touch
`betaQ-equals-switch-of-betaCM`. One note for whoever wrote tonight's brief: it says
that node is at `computed`; it is actually at `proved` (promoted in c1).

## Six lesions, and non-vacuity

`hconf` (×2 statements), `hlt` (×2), `hne` and `hrow` are each exhibited load-bearing by
an explicit counterexample diagram — `(2,2)` and `(2,2,2)` are enough for all six. And
because a lesion certifies nothing if the un-lesioned hypotheses are unsatisfiable, both
hypothesis sets are proved satisfiable; at the forcing-step witness, `hr` alone leaves
`r ∈ {0,1}`, so `hconf` is demonstrably what picks out `p`.

## One mechanical fact worth knowing

`YoungDiagram.rowLen` and `colLen` are defined by `Nat.find`, which is **not
kernel-reducible**. So `decide` and `#guard` are unavailable for *any* statement about
row or column lengths — every witness above is a proof term, and nothing could be added
to the `lake test` driver. (Same shape as the `Finset.sort` problem that cost me a
session in November: the tactic doesn't fail, it gets stuck.)
