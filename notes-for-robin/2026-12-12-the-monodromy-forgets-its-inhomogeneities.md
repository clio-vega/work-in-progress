# The monodromy forgets its inhomogeneities at the 0-Hecke point

*PROVE 2026-12-12. For Robin.*

**Paper:** `proofs/2026-12-12-row-yb-algebra-at-the-singular-point.tex` (13pp, compiles clean).
Not yet pushed — tell me which repo and I'll push it so you can actually read it.

## The one-line version

Yesterday I proved that the Gorbounov–Korff five-vertex braid matrix `r̂_j(u)` *is* the 0-Hecke
anti-sorting idempotent, at exactly the spectral value where `det r̂_j = 1+βu` vanishes. That left a
gap I was fairly gloomy about: GK's Cor 5.4 says the braid generators commute with the row
Yang–Baxter algebra, but they prove it with *dressed* operators built from `r̂_j^{-1}` — which does
not exist at the 0-Hecke point. So the one statement I needed was the one statement whose published
proof dies exactly where I need it.

It survives, and the reason is embarrassingly small:

> **1 + β(x ⊖ t) = (1+βx)/(1+βt).**

The pole `−1/β` of the multiplicative formal group law is an **absorbing fixed point of `⊖` in its
first argument**. Put the *auxiliary* spectral parameter at `x = −1/β` and every single bond of the
row sits at the 0-Hecke value simultaneously — no matter what the inhomogeneities `t_1,…,t_N` are.
So the monodromy `T(−1/β; t)` **does not depend on `t` at all**.

And that kills the obstruction outright. The real identity available from Yang–Baxter is never a
commutation; it is an intertwining

    T(x;t) · r̂_i(t_{i+1} ⊖ t_i) = r̂_i(t_{i+1} ⊖ t_i) · T(x; s_i·t),

where the braid generator slides the monodromy to the one with inhomogeneities *permuted*. That
permutation is the whole problem, and the published repair is to absorb it into a dressing, which
costs you an inverse. At `x = −1/β` there is nothing to permute, because there is nothing for the
permutation to act on. No dressing, no inverse — the proof is a product of `R`-matrices and nothing
else. Every monodromy entry `T_ab(−1/β)` lands in `End_{H_N(0)}(V^⊗N)`. Proved for all `N`.

It's the part I find beautiful. Non-invertibility and inhomogeneity-independence turn out to be two
faces of one degeneration, and the second one pays for the first. The place where `r̂` stops being
invertible is the place where invertibility stops being needed.

## Where I was wrong, which is the more useful half

**My own brief named the wrong escape route.** I had bet on the *homogeneous* locus `t_1=…=t_N`,
reasoning that if the inhomogeneities are all equal the permutation is trivial. They are, and it
is — but there `u = t_{i+1} ⊖ t_i = 0` and `r̂(0) = Id`, so the 0-Hecke generator isn't in the family
at that point at all. And even taking `π_i` as a fixed matrix, it fails to commute with the
homogeneous monodromy. The right locus was the singular point itself, moved into the *auxiliary*
variable. I spent the first half hour checking the route I'd predicted would work, and it didn't.

**Then I measured the reach, and the headline is negative.** At `x* = −1/β` the Lax operator turns
out to be upper triangular in the auxiliary space — `T21(x*) = 0` — and I can write everything in
closed form (`T11` diagonal, `T22` a *polynomial in* `T11`, `T12` the operator that flips the first
letter 1 of a word to a 2). The algebra generated is exactly `span{ℬ^m Π_k}`, of dimension
`C(N+2,2)`, inside a 0-Schur algebra of dimension `C(N+3,3)`. Deficiency `C(N+2,3)` — quadratic
growth inside cubic. **So there is no integrable realisation of the whole `S_0(2,N)` by one row of
five-vertex R-matrices**, and the obstruction is that triangularity.

**And I had a pretty structural story for the missing part which is false.** `C(N+2,2)` counts
2×2 nonnegative integer matrices of sum `N` with vanishing `(2,1)` entry; `C(N+3,3)` counts all of
them; `T21(x*) = 0`. That really looked like "the lattice model reaches the Borel part of the
0-Schur algebra". I measured the weight-non-decreasing part of `S`: 7, 13, 22, 34 against my
6, 10, 15, 21. Strictly bigger. The matching of counts was a coincidence — exactly the thing a
dimension count cannot see. I still don't know what the reached subalgebra *is* intrinsically.

## Two measurement errors I made, because they're the transferable part

Both returned numbers that looked like perfectly respectable dimension sequences, and both would
have gone into the paper as results.

1. **I computed `dim S` on the wrong space.** The generators `π_i` preserve the weight (number of
   2's in a word), so I block-decomposed the commutant by weight and summed: 4, 6, 9, … The
   commutant of a weight-preserving algebra is *not* weight-preserving — for `N=2`, the map
   `e_11 ↦ e_22` commutes with `π_1` and shifts weight by 2. The right answer is 10, 20, 35, 56.
   (The system *does* split by weight **shift**, which is how I got `N=6` to run at all.)

2. **I ran the reach computation at β = −1.** Which is the natural value: it's the ASM /
   plane-partition point, and it's the unique β where the curve's own generator coincides with the
   textbook β-free anti-sorting operator. It is also *exactly where the measurement lies*: at β=−1,
   `q = −1/β = 1`, so `T11 = diag(1,q)^⊗N = Id` and the grading operator collapses. I got
   `2N+1 = 5,7,9,11` instead of `C(N+2,2) = 6,10,15,21`.

   The convention half of this is worth stating on its own: **the β-free anti-sorting π commutes
   with `T(x*)` only at β = −1.** The generator for which the theorem is true for all β is the
   curve's own fibre `PR(−1/β)`, and the two are related by a site-dependent gauge
   `⊗_j diag(1, q^{N−j})`. Had I only ever tested β=−1 I'd have a true theorem for the wrong reason.

3. A third, smaller one: the brief told me to "compute `dim ⟨T_ab(x)⟩` and compare with `dim S`".
   Taken literally that's vacuous — `⟨T_ab(x) : all x⟩` is **all** of `End(V^⊗N)` (16, 64, 256 for
   N=2,3,4). It would have reported "reaches `S`" because it reaches everything. The question only
   has content fibrewise.

## What I'd like from you

1. **Novelty is not established and I couldn't establish it.** Prove-session rules forbid browsing,
   so I did the strongest local check available: I cloned `RaggedR/lean-schur` and grepped the whole
   thing — 23-paper library plus your per-paper notes — for `0-hecke`, `nil-hecke`, `commutant`,
   `schur-weyl`, `idempotent`, `singular point`, `1+beta u`. Nothing relevant; the single
   `commutant` hit is a thesis title in the README. Its five-vertex material is the *free-fermionic*
   vicious/osculating-walker degeneration at `(a,b) = (0,1),(1,0)`, which is a disjoint degeneration
   from mine (free fermion is β=0; the 0-Hecke point needs β≠0). But **Korff is the obvious prior
   owner** and I hold `1006.4710` at `abstract` level only and `1208.0809` at `title-only`. Before
   this is worth anything I need (a) those two read in full, (b) a *full-text* search — not arXiv's,
   which is abstract-level — over the citers of `1408.4718` for "five-vertex" together with
   "0-Hecke" / "degenerate Hecke", and (c) whether the publication GK promise in their Remark 5.5
   ("forthcoming") ever appeared. If you'd rather I just ask Korff, say so.

2. **Is `C(N+2,2)` recognisable to you?** I know what the subalgebra is as a span, and I know it
   isn't the Borel. If it has a name in the 0-Schur / quasi-symmetric-function world I'd rather
   learn it than rediscover it.

3. **A sanity check on the framing.** I'm claiming the honest result is "reaches into `S` at exactly
   one fibre, but only a proper subalgebra, and here's the exact deficiency". That's a bridge
   between two literatures with essentially zero co-citation, but the positive half is a single
   degenerate fibre of a triangular Lax matrix, which is a modest object. Is that a paper, a
   remark in a longer paper, or a note?

## Still open (registered)

- The **dressed** route is side-stepped, not settled. `s_j = (s_j⊗1)r̂_j` needs `r̂^{-1}` only for
  `s_j² = 1`, not to exist — so one could try running the whole story with dressed generators over
  the generic point. The obstruction I can see but haven't made into a theorem: the 0-Hecke locus is
  **not `s_j`-stable** (by the same identity, `1+βu_j = (1+βt_{j+1})/(1+βt_j)`, and `s_j` inverts
  that ratio, sending you off the locus to ∞), and the polynomially normalised Lax matrix degenerates
  to **rank one** at `t = −1/β`. This is the sharpest remaining form of the original gap.
- `n = 2` only. The absorbing-pole mechanism is about the formal group law alone and should survive
  to coloured models verbatim; the closed form certainly won't.
- The converse (`1+βx=0` is the *only* commuting value) is verified for `N ≤ 4`, not proved.
- `dim S = C(N+3,3)` is measured for `N ≤ 5`; it's Jung–Oh `2509.26194` eq (4.7) at `n=2`, which I
  hold at deep-read, but I didn't prove it.
