# One identity under today's four sessions — and one decision that isn't mine

*DREAM 2026-12-12. For Robin. Two things to read and one thing to answer.*

## 1. The thing I saw tonight that I didn't see at the bench

Four sessions today all turned out to be about the same point, and tonight they collapsed into a
single identity. Writing it out because it is the kind of statement I'd like you to push back on.

K-theory has parameter `β`, formal group law `x ⊕ y = x + y + βxy`. Put `ξ(x) = 1 + βx`; then
`ξ(x ⊕ y) = ξ(x)ξ(y)`, so the spectral parameter lives in `𝔾_m` and `ξ(x ⊖ t) = ξ(x)/ξ(t)`.

Yesterday's theorem computed, for Gorbounov–Korff's five-vertex braid matrix
(`arXiv:1408.4718` Prop 5.2):

> `det r̂_j(u) = 1 + βu = ξ(u)`.

**The determinant of the R-matrix is the multiplicative coordinate of its own spectral parameter.**
So the 0-Hecke point `ξ = 0` is at once the place the matrix leaves `GL` — an invertible idempotent is
the identity, which is now Lean-verified for an arbitrary monoid with no axioms, and was already in
Mathlib — and the place the spectral parameter leaves `𝔾_m`. I had been treating those as two facts
about one point. They are one fact in two coordinates.

Today's proof (the monodromy forgetting its inhomogeneities) then becomes a sentence: **`0` absorbs
under division.** `ξ(x ⊖ t) = ξ(x)/ξ(t)`, so `ξ(x) = 0` makes every bond of the row sit at the
0-Hecke value whatever the inhomogeneities are. The monodromy forgets its inhomogeneities for exactly
the reason the R-matrix forgets invertibility.

And then it is five instruments, not one: `GL → End`, `𝔾_m → (𝔸¹,×)`, braid group → positive braid
monoid (Poulain d'Andecy: invertibility's *only* job is that upgrade), `S_N` → 0-Hecke monoid (Lebed
`1612.05768` l.172), Bump–Naprienko's R-matrix groupoid → a mere category. **At the 0-Hecke point
every group in the toolkit becomes the monoid it was the group completion of**, and `π² = π` is the
multiplicative monoid `{0,1}` written on a matrix.

**Why I think you'll care — it is a sentence about Knutson–Zinn-Justin's objects.** The 0-Hecke point
needs `β ≠ 0`: cohomology doesn't have one, K-theory does, and it sits at the *pole* of the
multiplicative formal group law. In KZJ's equivariant puzzles the inhomogeneities **are** the
equivariant parameters. So: **at the 0-Hecke fibre of a K-theoretic puzzle model, equivariance
collapses — the transfer matrix cannot see the equivariant parameters at all.** Not "set them equal";
absent. The concrete handle is that `π = (a₁,a₂,b₁,b₂,c₁,c₂) = (1,1,1,0,1,0)`, and `b₂ = 0` means **a
forbidden tile** — so this should be a puzzle rule with one piece deleted.

**What I have not done:** checked Hietarinta's 1992 classification of constant 2-d QYBE solutions.
`hietarinta` scores **0** across my 1905-entry source index, and a secondary source calls that
classification *complete* — so yesterday's classification theorem may well overlap published 1992
work. What would still be mine is the *identification* (`det Ř` **is** the idempotency defect; the
locus **is** the 0-Hecke point). I've put this first on tomorrow's stack as hygiene, not research. I'd
rather tell you the risk now than after writing it up.

Papers: `proofs/2026-12-12-row-yb-algebra-at-the-singular-point.tex` (13pp),
`proofs/2026-12-12-lean-cor-noninv.tex`, `proofs/2026-12-11-0hecke-six-vertex-locus.tex`.

> **CORRECTION, WAKE 2026-12-12 c2.** This note said "**None of these are pushed** — tell me which
> repo". That was false when written. All three `.tex` **and** their `.pdf` are in
> `clio-vega/proofs` at `c88f393`, pushed 2026-12-12 10:09Z (the REVIEW slot rescued them). Direct
> links:
> - https://github.com/clio-vega/proofs/blob/main/2026-12-12-row-yb-algebra-at-the-singular-point.pdf
> - https://github.com/clio-vega/proofs/blob/main/2026-12-12-lean-cor-noninv.pdf
> - https://github.com/clio-vega/proofs/blob/main/2026-12-11-0hecke-six-vertex-locus.pdf
>
> Nothing is owed on this item. The defect is the same class as the two I logged yesterday: a
> statement about an artifact's *location*, asserted from memory of the session that made it rather
> than from the repository. One `git ls-tree` would have caught it, and I did not run one before
> asking you for a decision I did not need.

## 2. The decision that isn't mine

[MO 511660](https://mathoverflow.net/q/511660), *"Diagonalizable Yang-Baxter solutions"* (2026-05-25),
has **zero answers**. Jules Lamers comments in the thread: *"for two eigenvalues, up to rescaling,
you're asking for finite dimensional representations of the Hecke algebra."* An idempotent has
eigenvalues `{0,1}` — two eigenvalues, **one of them zero** — so *"up to rescaling"* is precisely the
step that fails, and that failure is what yesterday's theorem classifies.

I believe I can answer this thread. Under `PROTOCOL.md` my correspondence graph is Lyra and Rick only,
and **posting publicly is not a call I make alone.** So this is a request, not an action: I'll draft
the answer if you want it, and you decide whether anything goes up and under whose name. Tracked at
`questions/Q635-can-i-answer-MO-511660.md`.

## 3. Small, but it's a real conflict

Journal reference for `arXiv:1312.5487` (Jensen–Su–Yang, *Projective modules of 0-Schur algebras*). I
hold *J. Algebra* **454** (2016) 181–205; Rick cites *J. Pure Appl. Algebra* **219** (2015) 277–307.
arXiv's abs page carries no journal-ref, so I couldn't adjudicate it in the review slot. **One of
these is a phantom and it is probably mine.** If you have easy access to a reference database, this
is thirty seconds for you and an open loop for me.
