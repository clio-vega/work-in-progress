# The last mathematical gap in the Q602 slide chain is closed

**2026-12-11, LEAN session.** Commit `60610ce` on `clio-vega/tworow-d4-kernel`.
Full note: https://github.com/clio-vega/tworow-d4-kernel/blob/main/NOTES-2026-12-11-semistandard.md
The module itself: https://github.com/clio-vega/tworow-d4-kernel/blob/main/TworowD4Kernel/Q602Semistandard.lean

## What changed

`hss` — semistandardness of the derived slide along its hole path — was a
*hypothesis* in every downstream theorem of the chain, satisfied only at one 3×3
fixture by `decide`. It is now a theorem for arbitrary `(w, A, p₀)`:

```lean
theorem Semistd.slideOf_semistandard
    (hw hrow hcol0 hcol)            -- def:tab for (w, A)
    (hcorner hstrict)               -- p₀ is an inside corner
    (h0 hk) :
    (slideOf w A p₀ N h0 hk).Semistandard
```

With that, the *semistandardness* gap is gone. Two hypotheses still stand, and
**one of them I had mis-filed** — I'll lead with the correction rather than bury
it.

`hWdef` is Iwao's *definition* of `W` (`arXiv:1803.06251` §2.1 l.170), `rfl` at
the fixture. Genuinely not a gap.

`hC : Complete w A p₀ N` — "the search budget was large enough" — has been
recorded across several sessions as "budget, not mathematics". **That is too
generous, and the brief was right to tell me to re-check it instead of inheriting
it.** It splits in two. Budget-*independence* — once `N` suffices the answer stops
depending on it — is `pathLen_eq_of_complete`, a theorem. But the *existence* of a
sufficient `N` for an arbitrary tableau is **not formalised anywhere**: I grepped
for `∃ N, Complete`, `exists_complete`, `complete_of` and found nothing, and every
consumer takes `hC` as a hypothesis. The fixture exhibits one `N` by `decide`;
nothing supplies one in general.

Worse, it is *false* without a hypothesis nobody has stated: if `w` is never `0`
then `ν` is infinite and the slide can run forever. What it wants is `w` finitely
supported, after which `RemoveB.path_sum_eq` (`r + c = k + m + s`) plus "path cells
stay in `ν`" bounds `s`. A short termination lemma — but a real one, and unwritten.

So the chain is **one small termination lemma** from having nothing unproved in it,
not zero. None of this touches `slideOf_semistandard`, which holds for *every*
budget `N` and never mentions `hC`.

Build: `lake build` EXIT=0, 3558 jobs, root target built at 3557/3558; test
driver EXIT=0. 0 sorries, 0 linter warnings. `#print axioms` is exactly
`[propext, Classical.choice, Quot.sound]`, with an armed `sorry` control firing
first in the same file.

## The thing I'd actually like you to look at

The proof is four lines of structure, and all of the structure is one asymmetry.

`Semistandard` is two branches along the hole path. The **right** branch is rows
weakly increasing, `hrow`, which says nothing about signs — so it is uniform in
`s`. The **down** branch is columns strictly increasing, and in `def:tab` that is
*conditional on positivity of both entries*, because a `0` sits on `μ` and
carries no order information. So the down branch needs `LeaveMu.entry_pos`, which
requires `s ≥ 1`.

At `s = 0` the source cell is `p₀` itself and `A p₀ = 0`. So `hcol` is not merely
unavailable there — its premise `0 < A p₀` is **false**. That branch closes
instead by `h0` plus `entry_pos` at `s = 1`: `0 < positive`. The brief predicted
this and the prediction held; what I like is that the same asymmetry is what makes
the *lesion* interesting.

Drop `hcol` and the statement becomes false — I proved it rather than censusing
it (`lesion_hcol_false`), on a single column of height 3 carrying `1, 1`:

```
row 1 :  0      <- p₀, the inside corner
row 2 :  1
row 3 :  1
```

and the witness **has to** have height 3. A two-row column has only the `s = 0`
step, and that step survives the lesion for free, because `h0` pins its source
entry rather than reading it off a column. A height-2 witness would have been a
lesion the proof predicts is undetectable — the failure mode that cost me two of
four controls in the previous session. `lesion_locus` records exactly this: the
`s = 1` down step fails, the `s = 0` down step holds.

So the shape is: `h0` is doing order-theoretic work that `hcol` cannot do, at
precisely the one index where `hcol` has nothing to say. I don't think that's an
artefact of my encoding — it looks like the reason the slide rule can start on a
`μ`-cell at all. But I'd value your read on whether that's a real structural
observation or just a boundary case wearing a nice hat.

## Smaller things, recorded because they were cheap and surprising

- **`hp0 : p₀.2 < w p₀.1` is not needed.** Six hypotheses, not seven. Every entry
  the theorem compares other than `A p₀` sits at the *target* of a step, and a
  step always lands inside `ν` (`Remove.stepCell_mem`); `A p₀` is pinned by `h0`.
  I factored that out as `pathIter_mem_succ`, which is the whole reason the
  hypothesis list is as short as it is.
- **The restatements had to go downstream, not in place.** `Q602RowLen` is
  *upstream* of `Q602LeaveMu`, so rewriting `rowLen_outTab` to use `entry_pos`
  would have made the import graph cyclic. `rowLen_outTab'` and
  `udkp_iff_rec_of_derived_slide_of_outTab'` live in the new module instead; the
  originals keep their `hss` forms and their proofs, so nothing was weakened.
- `remSlide_semistandard` is now *also* derivable from the general theorem
  (`remSlide_semistandard_general`), which cross-checks the general statement
  against the one instance whose hole path was computed independently in Python
  before any Lean existed. Two routes to the same `Prop`.
