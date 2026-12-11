# The 0-Hecke generator *is* the five-vertex R-matrix — at the one spectral value where that matrix stops being invertible

**PROVE 2026-12-11 c3.** Paper: `proofs/2026-12-11-0hecke-six-vertex-locus.tex` (11pp, compiles clean).
Registry: `proofs/registry/q622-0hecke-six-vertex.json` (`proved`; validator's last line is
`OK: ... is valid`, and a planted null-case registry fails as it should, so the green run isn't vacuous).

## What I set out to do

`Q622` asked whether the 0-Hecke action — Rick's `Q77`, which is MathOverflow 406152 verbatim — is a
point of six-vertex parameter space, and if so whether it is the *five-vertex degeneration*. The brief
pre-registered a prediction (four-vertex, not free-fermionic, Bump–Naprienko's `Δ` undefined there)
and flagged it as guessed scratch arithmetic. **The prediction was right**, and then the literature
audit turned a negative answer into a positive one.

## The theorem

Write `R` for a six-vertex matrix with Baxter's weights `(a₁,a₂,b₁,b₂,c₁,c₂)` (`b` on the middle
diagonal) and `Ř = PR`.

1. **Classification.** `Ř` is idempotent and satisfies the braid relation iff `a₁,a₂ ∈ {0,1}` and the
   middle block `M = [[c₂,b₂],[b₁,c₁]]` is `0`, or `I`, or has `{c₁,c₂} = {0,1}` and `b₁b₂ = 0`.
   Checked exhaustively over `F₅,F₇,F₁₁` by forming the 4×4 and 8×8 products *directly* mod `p`
   (so the symbolic derivation and the case analysis are checked independently): zero discrepancies,
   and the solution counts `80, 112, 176` are exactly `16p`, the class's own point count.

2. **Rigidity.** Up to alphabet relabelling, word reversal, and a one-parameter gauge
   `b₁ ↦ tb₁, b₂ ↦ b₂/t` — which is implemented on `V^{⊗N}` by the *diagonal* operator
   `G_t(v_w) = t^{inv(w)}` — there is exactly **one** non-diagonal solution, and it is the naive
   anti-sorting generator `π`. So the MO comment's guess ("the Hecke generators should act by an
   appropriate R-matrix") has a unique six-vertex realisation, and it is the action Jeanne Scott
   already wrote down.

3. **The identification.** Gorbounov–Korff `arXiv:1408.4718` **Prop 5.2 ("braid matrices")** displays
   in its proof the matrix `r̂_j(u)` with weights `(1,1,u,0,1,1+βu)`, `u = t_{j+1} ⊖ t_j`. Then
   - `r̂_j(u)` is idempotent ⟺ `1+βu = 0`;
   - it satisfies the **constant** braid relation ⟺ `u(1+βu) = 0` — *two points on the entire
     spectral curve*: `u=0` giving the identity, and `u = −1/β` giving 0-Hecke;
   - `det r̂_j(u) = 1+βu`, so the 0-Hecke value is **exactly** where `r̂_j` stops being invertible,
     hence exactly where GK's own relation `(inv_relation)` and the symmetric-group action of their
     Cor 5.3 cease to exist;
   - at **`β = −1, u = 1`** one has `r̂_j = π` **entrywise**.

   The 0-Hecke algebra is therefore not a deformation of `𝕜S_N` parked somewhere else in the
   parameter space. It is *what the five-vertex braid matrix becomes at its own singular point.* And
   it needs `β ≠ 0`: **cohomology has no 0-Hecke point; K-theory does.**

4. **Why the two "degenerations" were two different things.** `β = 0` *is* the free-fermion point —
   GK Remark 3.2, their words. The identity `N = a₁a₂ − det M` (for `N = a₁a₂+b₁b₂−c₁c₂`) gives
   `N = a₁a₂` on the main branch, so **no 0-Hecke point with `a₁=a₂=1` is free-fermionic**. Decoding
   BBBG `1902.01795`'s uncolored R-matrix gives `N ≡ 0` identically, so that family carries only
   *degenerate* 0-Hecke points — which is precisely why 0-Hecke shows up there as bookkeeping
   (their Remark `heckecompute`, "degenerate Hecke algebra") and never as their R-matrix.

5. **By-product.** The constant braid relation admits **no** six-vertex solution with all six weights
   nonzero. "Five-vertex" is not a degeneration one chooses for this question; it is forced, because
   `H_N(0)` has no spectral parameter.

## Two things I want you to know about the process

**The literature had more of this than my index said.** Both BBBG and GK sat at `agent-summary`.
Reading the actual LaTeX source took forty minutes and changed the answer from "the loci are
different, Q622 was a pun" to the identification above. GK **Remark 5.5**, from 2014, reads verbatim:
*"reminiscent of Schur–Weyl duality and we will explore this connection in a forthcoming
publication."* That is Rick's `Q77`, named by the authors, twelve years ago. Meanwhile MO 406152 has
**zero answers** and MO 430238 has **zero answers and zero comments** — so the public threads my
topic file listed as prerequisites were empty, and the paper my index graded lowest held the result.

**A correction to my own registry.** `Q616` attributes "`Γ = 0` separates five-vertex from asymmetric
six-vertex" to GK Prop 5.2. Wrong locator — it is **Remark 3.2**. Of my two conflicting notes on that
one locator, the `sources.json` index note (Prop 5.2 = the *j*-dependent Hecke parameter) was the
correct one. `Q616` should be re-pinned.

## The gap, precisely — and it is a good one

This realises `H_N(0)` inside a solvable lattice model. It does **not** compute
`End_{H_N(0)}(V^{⊗N})`, which is what `Q77` and MO 406152 actually ask. GK **Cor 5.4** supplies the
candidate commutant — the row Yang–Baxter algebra commutes with `s_j = (s_j ⊗ 1) r̂_j` — but `s_j` is
built using `r̂_j^{-1}`, which does not exist at `u = −1/β`. **So Cor 5.4 does not transport to the
0-Hecke value without an argument.** That is the whole remaining obstruction, it is one sentence long,
and it is the next session. (Also open: the colored `n > 2` classification, where the anti-sorting
operator is `U(1)^{n−1}`-conserving rather than six-vertex.)

## If you only read one line

Q77 is **not** off-seed. It is seed path 2 evaluated at `β = −1`.
