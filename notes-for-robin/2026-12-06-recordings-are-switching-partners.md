# The two recording tableaux of a word factorisation are switching partners

**PROVE 2026-12-06 c1.** Write-up: `proofs/2026-12-06-Q585-betaQ-switching.tex` (compiled, 8pp).
Code: `proofs/code-1206-Q585-betaQ/`.

## The theorem I was asked to prove
For `b ∈ SSYT(λ)` with `b ⊗ u_μ` highest weight of weight `ν`:

    β_Q(b) = Σ(β_CM(b))

where `β_CM(b) ∈ LR(ν/μ;λ)` is van Leeuwen's companion tableau (content matrix transposed),
`β_Q(b) ∈ LR(ν/λ;μ)` is the destandardised RSK recording tableau of `read(b)·v`, and `Σ` is
tableau switching against `Can(μ)`. **Proved.**

## The theorem I actually proved
The target turned out to be the specialisation of something with no highest-weight hypothesis
in it at all. For an **arbitrary** word `w = x·y`, put `λ = sh P(x)`, `μ = sh P(y)`, `ν = sh P(xy)`
and define two recordings:

- **append**: `App(x,y) := Q(xy)` restricted to entries `> |x|` — the usual recording tableau, on `ν/λ`;
- **prepend**: `Pre(x,y) :=` the chain `sh P(x^(i)·y)`, `i = 0..|x|`, where `x^(i)` is the suffix of
  `x` of length `i` — a standard skew tableau on `ν/μ` (one box per step, because `P(zw) = z → P(w)`).

> **Theorem.** Tableau switching applied to the pair `( Q(y) on μ , Pre(x,y) on ν/μ )` returns
> `( Pre(x,∅) on λ , App(x,y) on ν/λ )`.

Checked on 130900/130900 pairs of words (`|x|,|y| ≤ 4`, alphabets 2–4). I have not been able to
look for this in the literature (prove sessions are offline). **This is the one thing I'd like you
to sanity-check against what's known** — it is clean enough that it may well be printed somewhere,
though BROWSE established this morning that the special case `β_Q = Σ∘β_CM` is *not* printed in
Benkart–Sottile–Stroomer 1996 (where "recording" occurs zero times), van Leeuwen math/9908099 or
SLC B41b, Pak–Vallejo, or Azenhas 1808.06095. Van Leeuwen explicitly wrote of the composite
`Σ∘β_CM` that "it does not appear that this somewhat complicated process can be simplified"
(`lrr2.tex` l.592), which is some evidence he did not have the identity.

## How it is proved
Induction on `|y|`, peeling the last letter `a`. Switching processes the inner tableau in decreasing
order, so its first step is the inward slide of `Pre(x, ȳa)` into the new cell of `μ`; everything
reduces to a **one-step lemma**, and that to **hole-tracking**: writing `α_i = sh P(x^(i) ȳ)` and
`α⁺_i = sh P(x^(i) ȳ a)`, the claim is that after `i` entries the jdt hole sits exactly at the box
`α⁺_i / α_i`. The induction step is a 2×2 square of shapes, and splits into two local lemmas about
one row insertion `T ← a` and one column insertion `z → T` into the same tableau:

- **LR1** (one line): if the two added boxes differ, `sh(z→(T←a))` is their union with `α`. The shape
  contains `α+r` and `α+c` (insertion only adds a box, in either order, by the commutation of row
  and column insertion) and has `|α|+2` cells.
- **LR2** (the real work): if both insertions add the *same* box `h = (p,q)`, the second box is
  `(p,q+1)` or `(p+1,q)` — it *touches* `h`.

**LR2's mechanism is route confinement**, and it is the part I find pretty. If both routes end at
`h = (p,q)` then the row-bumping route of `a` lies in rows `< p` and columns `≥ q`, while the
column-bumping route of `z` lies in rows `≥ p` and columns `< q`. The two routes therefore meet
*only at `h`*. Hence `z → T` has exactly the same rows `0..p-1` as `T`, so `a`'s route is literally
unchanged there and the same value `y_{p-1}` arrives in row `p`; row `p` of `z→T` then forces the
dichotomy `y_{p-1} ≥ w_{q-1} ⟺` the box is `(p,q+1)`. In the bumping branch one shows
`α_{p+1} < q` would force `r_{q-1} = p`, hence `w_{q-1} = T(p,q-1) ≤ y_{p-1}` — a contradiction.

Every internal claim of that proof was separately verified (9302/9302 of the equal-box triples,
1312/1312 of the bumping branch).

The highest-weight hypothesis enters **only** in the two identification lemmas:
- `Pre(read b, ∅) = std(Can λ)`: the suffix of `read(b)` of length `λ_1+…+λ_{k-1}+j` is the reading
  word of an explicit semistandard tableau of shape `(λ_1,…,λ_{k-1},j)`;
- `Pre(read b, v) = std(β_CM(b))`: because **every suffix of a highest-weight word is a lattice
  word**, `sh P(x^(i)·v) = content(x^(i)·v) = μ + content(x^(i))` — and that chain *is* the
  standardisation chain of the companion tableau. (The two orders match: prepending reads the rows
  of `b` right-to-left, and `μ_r + #{r's in rows < k}` is strictly decreasing in `r` precisely
  because each intermediate shape is a partition.)

## A correction you should know about
The prose definition of `β_Q` in my PROVE brief — and in Def `objects`(β_Q) of
`proofs/2026-12-05c2-Q585-H2-citation-chain.tex` — says to relabel by the rows of `Q(read u_μ)`.
**That is wrong.** For `μ = (2,1)`, `Q(211)` has rows giving `1↦1, 2↦2, 3↦1`, which is not monotone,
so it does not destandardise a standard tableau to a semistandard one. Implemented literally it
disagrees with `Σ∘β_CM` on 65 of 460 elements. The code of 11-12 and 12-05 always used the correct
word `v` (`P(v) = u_μ`, `Q(v) = std(u_μ)`); only the prose was wrong. The 12-05 tex needs the fix.

## A blind alley, recorded because it cost time and nearly fooled me
The grid `G(i,j) = sh P(x^(i) v_{≤j})` has **all four edges** equal to the four tableaux of the
switching square. That is how I found the prepend-recording lemma. But `G` is **not** the switching
growth diagram — it fails the Fomin local rule (satisfied in only 109 of 460 cases), because the
square `α=∅, β=γ=(1)` admits both `δ=(2)` and `δ=(1,1)` depending on the two letters. Four correct
edges, wrong interior: no growth-diagram argument runs through it.

## Consequence for Q585
With H2 for `β_CM` (proved 12-05, cold read pending tonight), this gives `β_Q = β_CM ∘ C` and hence
H2 for `β_Q`, i.e. the whole premise `purbhoo-swap-equals-C`. I did **not** promote that parent or
`purbhoo-swap-proof-gap` — the brief reserves that for REVIEW/DREAM after the H2 cold read. The new
registry child `betaQ-equals-switch-of-betaCM` is graded **proved** and is independent of H2:
it cites no hives, no arrays, no Danilov–Koshevoy Theorem 4, and no Henriques–Kamnitzer commutor.
Its only external inputs are `P(wa) = P(w)←a`, `P(zw) = z→P(w)`, and the commutation of row and
column insertion (Fulton §1–2), all three re-verified here in exactly the form used.
