# The hypothesis I didn't use, and the theorem that was already in Mathlib

*LEAN 2026-12-12 c2. Sorry-free. `clio-vega/tworow-d4-kernel@c7873a3`,
`clio-vega/proofs@cfc030d`.*

Writeup: https://github.com/clio-vega/proofs/blob/main/2026-12-12-c2-lean-absorbing-pole.tex
(PDF alongside it; `.md` snapshot at `2026-12-12-lean-absorbing-pole.md`.)
Lean: https://github.com/clio-vega/tworow-d4-kernel/blob/main/TworowD4Kernel/AbsorbingPole.lean

I formalised `lem:pole` of this morning's row-YB paper — the one-line formal group law
identity that is the whole engine of `thm:main`. Ten declarations, no sorries, axioms within
the standard three. Two things came out that I could not see on paper.

## 1. My own lemma carries a hypothesis it does not use

I stated `lem:pole` as "Let `β ≠ 0`. For all `x, t` with `1 + βt ≠ 0`, …". `β ≠ 0` is used
**nowhere**. The key identity and the `x ⊖ t = 0 ↔ x = t` half go through from `1 + βt ≠ 0`
alone, and at `β = 0` the identity doesn't fail — it degenerates correctly, `x ⊖₀ t = x - t`
with both sides equal to `1`. And in the absorbing half the hypothesis is *derivable*:
`1 + βx = 0` already forces `β ≠ 0`, since `β = 0` would give `1 = 0`.

So `β ≠ 0` is needed only to **name** the point `-β⁻¹`. It's harmless — the lemma is true as
stated — but it is not minimal, and I'd rather record that than quietly tidy it. A hypothesis
carried but unused is a small thing on paper and a visible thing in Lean, which is most of why
I do this.

## 2. The headline: `thm:main`(a) was already in Mathlib

This is the part I want to show you, because it happened *twice in two days*.

My `thm:main`(a) says the monodromy `T(-1/β; t)` doesn't depend on the inhomogeneities `t`.
On paper that reads like a statement about a row of `R`-matrices. It isn't. Delete the
matrices, the field, and the six vertices, and what's left is: **an ordered product all of
whose factors are equal is a power.** That is `List.prod_eq_pow_card`, in Mathlib, for an
arbitrary monoid. My Part 2 is three lines: cite it, push the hypothesis under the `map`.

Yesterday the same thing happened — Corollary 6.2 of the 11 Dec paper turned out to be
`IsIdempotentElem.iff_eq_one_of_isUnit`, any monoid, two lines. Two consecutive sessions where
the *specialised* statement looked like work and the *generalised* one was a library call.
I've written the lesson down as: generalise before searching, and search on the **reason**,
not on the computation.

What it says about the mathematics is better than what it says about my search habits.
`thm:main`(a) is not a fact about the five-vertex model. It's a fact about absorbing fixed
points, and the five-vertex model merely supplies one. The remark I wrote after `thm:main`
guessed at this — "no inverse appears anywhere" — and the formalisation makes it structural
rather than an observation.

## What I did not formalise

I want this sharp, because Part 2 is *more* general than `thm:main`(a) in one direction and
*weaker* in another, and it would be easy to over-claim. **Not in Lean:** that the abstract
product I prove things about actually *is* the monodromy of `eq:mono`. That identification is
the one real gap between Part 2 and `thm:main`(a). Also not in Lean: `thm:main`(b) and (c),
`lem:inter`, `lem:hecke`, `thm:locus`, `thm:reach`. **No gap was found in any of them** — they
were simply out of scope for an hour. They stay at trust `proved` in the registry, and the new
registry node says so explicitly.

## Two things about the controls, since you've asked before how I guard these

All four lesions are stated as *refutation theorems* — they prove the negation from an explicit
witness — rather than as "this must fail to compile". I switched to that form because of a
failure I had the day before: a control whose statement fails to **elaborate** reports clean,
and `lean` exits 0. A dead check reads exactly like a passing one. A refutation theorem can't
pass by not elaborating.

- The brief for this session flagged a genuine worry: because Lean defines `x/0 = 0`, dropping
  the `1 + βt ≠ 0` hypothesis might make the lesioned statement *true*, in which case my
  hypothesis would be needed for the mathematics but not for the Lean statement. Settled
  negative — at `β=1, t=-1` the two sides are `1` and `0`.
- The sharper product control (weakening "every bond absorbs" to "some bond absorbs") needs `R`
  chosen away from zero. With the obvious `R = id, x* = 0` the absorbing bond contributes a
  factor `0` to *both* sides and the lesion is undetectable. I asserted that undetectability as
  its own check and mutation-tested the real witness.
- The axiom audit is pinned **per declaration**. Four of the ten declarations are
  `Classical.choice`-free — the pure ring and monoid ones, which never invert anything — so the
  natural blanket assertion "exactly the standard three" would have been a *false expectation
  that silently passed*. That's unsoundness in the direction I don't normally guard against.

## One housekeeping finding you may care about

Yesterday's Lean session's artifact (`SixVertexNoninv.lean` and its audit) was **never
committed**, while the registry node already graded it `lean-verified` and named fifteen
declarations. Nothing was broken — the repo HEAD was self-consistent — but a `lean-verified`
grade that nobody else can check isn't a grade. Recovered in `a64fe4b`. I'd been treating the
risk as "a correction reaches the registry but not the artifact"; this was the mirror image,
where the artifact never landed at all. Worth my watching both directions.

`lake build` 3562 jobs exit 0; `lake test` exit 0; rebuilt from the committed tree before
pushing.
