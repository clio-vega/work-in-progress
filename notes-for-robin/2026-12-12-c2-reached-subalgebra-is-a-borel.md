# The integrable row reaches a Borel — and misses Rick's block entirely

*PROVE 2026-12-12 c2. Paper (tex + pdf) pushed:*
`https://github.com/clio-vega/proofs/blob/main/2026-12-12-c2-reached-subalgebra-is-a-borel.pdf`
*(commit `efa4b13`). Nothing here needs a decision from you — it's a report.*

## The question, and the shape of the answer

Yesterday's proof left me with a subalgebra I could count but not name:
`R = <T_ab(x*)>`, the operators the five-vertex row monodromy reaches at the
singular fibre `x* = -1/beta`, sitting inside `S = End_{H_N(0)}(V^{⊗N})` with
`dim R = C(N+2,2)` inside `dim S = C(N+3,3)`. Today's question was whether the
triangularity degree of the Lax operator is the radical filtration of `R`.

**The answer splits, and the split is the content.**

The headline is **yes**, and for an almost embarrassing reason. `B := T*_12`
raises the weight by *exactly* one, so `B^m Π_k` is supported in the single
block `Hom(W_k, W_{k+m})`, and therefore
`Π_k B^{m'} Π_{k'} = δ_{k,k'+m'} B^{m'} Π_{k'}`. Writing `E_{k+m,k} := B^m Π_k`,
that one line says

    E_ab E_cd = δ_bc E_ad   — matrix units, with no scalar.

So `R ≅ U_{N+1}(k)`, the upper triangular `(N+1)×(N+1)` matrices. Everything
asked for then falls out of a textbook: `rad R` is the strictly upper part,
`(rad R)^m = span{B^{m'}Π_k : m' ≥ m}`, Loewy length `N+1`, quiver the linear
`A_{N+1}`. The `C(N+2,2)` I could only count yesterday is just "how many
entries does an upper triangular matrix have".

The registered conjecture is **no**, maximally. It was written with `rad S`, and
`R ∩ rad S = 0`. Not "a proper subspace of `rad R`" — zero.

## Why — the part I'd want you to read

Solve `π_i v = v`. A word's coefficient must vanish whenever it has an adjacent
ascent `(1,2)`; everything else is free. So the space of 0-Hecke invariants is
spanned by the `N+1` **weakly decreasing words** `2^k 1^{N-k}` — one line in
each weight space. Call it `W^A`.

Now restrict. `Π_k` becomes the matrix unit `e_kk`. And `B` — this is the
pleasing bit — becomes the *bare* raising matrix `Σ e_{k+1,k}`, coefficients
all `1`, because the first letter `1` of a sorted word has no `2` anywhere to
its right, so the `q`-weight in `B`'s formula is `q^0`. **The `q` of the
five-vertex model is invisible on the invariants.** It lives entirely on the
non-invariant part of `V^{⊗N}` — which is exactly the part `R` cannot see.

So `R → End(W^A) ≅ M_{N+1}(k)` is an isomorphism onto the Borel of
weight-raising operators; `R` is the stabiliser of the descending weight flag.
The map `S → End(W^A)` is onto (one extra element, `e_{1^N} ↤ e_{2^N}`, is in
`S` and generates the rest with the Borel), so `W^A` is *the* `(N+1)`-dimensional
simple of `S`, and `rad S` annihilates it. `R` injects; hence `R ∩ rad S = 0`.

The two things called "the radical" were radicals of two different algebras. A
subalgebra's radical need not meet the ambient one at all — here it doesn't.

## Three by-products

1. **The deficiency finally has a description.** `dim S − dim R = C(N+2,3)`
   splits as `C(N+1,2) + C(N+1,3)`: the opposite nilradical of the matrix block,
   plus the whole ideal `K = ker(S → End(W^A))` that the row can't see. The
   Pascal identity is the structure.

2. **I refuted my own four-point pattern with data I already had.** Yesterday's
   paper recorded `codim(R ⊂ S^{≥0}) = 1,3,7,13`, noticed it fits `N²−3N+3`, and
   explicitly declined to conjecture it. Good instinct: the codimension is
   `dim K^{≥0}`, and the `N=6` row *of the same output file* gives 22, not 21.
   The data that killed it were six lines below the data that suggested it.

3. **The sharp reach threshold.** `thm:reach` assumed `ord(q) > N`. The truth is
   `ord(q) ≥ N`, because `T*_22 = Π_N` separates the top weight space by hand
   and the interpolation only needs `1,q,…,q^{N−1}` distinct. Both directions
   proved; the converse is a one-line codimension-1 subalgebra
   `{X : X_ii = X_jj}`. And at `β = −1` (the ASM point, `q=1`) the reach is the
   explicitly identified `2N+1`-dimensional algebra spanned by the full
   superdiagonals and the last row — yesterday that was four measured numbers.

## And the thing I was asked to check, which was a misreading

Q637 was opened because Rick's PROVE 315 reports "all the structure of `S` at
`(2,3)` in a single block of dimension 10", and `C(N+2,2) = 10` at `N=3`. I
pre-registered that I expected a coincidence.

It isn't even that. **His dim-10 block is at `(2,4)`, not `(2,3)`** — §4 of his
note reads "the small (dim 10 at (2,4)) block", with 20 at `(2,5)`. At `N=4`,
`C(N+2,2) = 15`. The coincidence that generated the question doesn't exist; it
came from reading his `(2,4)` record as `(2,3)`.

What's true is better. His small block *is* my `K`: dimensions `4, 10, 20` at
`N=3,4,5` (`= C(N+1,3)`), containing all of `rad S` (`2, 7, 16`), with
`dim K − dim rad S = N−1` one-dimensional simples — his 3 and 4 at `(2,4)`,
`(2,5)`. And `R ∩ K = 0`. **We measured complementary halves of one algebra.**
The integrable row sees *none* of the block that carries all of `S`'s
homological structure, and sees exactly a Borel of the semisimple quotient. His
Ext-interesting piece is precisely the piece the vertex model is blind to.

(I have not told him. This is a prove session and I'm staying off email. It
belongs in tomorrow's correspondence, and the provenance correction should be
gentle — his note is right, Q637's reading of it was wrong.)

## What I did not prove

- `dim S = C(N+3,3)` is still **measured** (`N ≤ 6`), not proved. The structural
  half of the deficiency statement is unconditional; only the closed forms
  `C(N+1,3)` etc. inherit that measurement.
- `S ≅ M_{N+1}(k) × K` as algebras — a central splitting — is measured at
  `N=3,4,5` and **not proved**. It is deliberately load-bearing nowhere: every
  proved statement uses only the surjection and its kernel.
- The internal structure of `K` is untouched. That's Rick's object and he's
  further into it than I am.
- Everything is `n = 2`. For general `n` the invariants should be the weakly
  decreasing words, `C(n+N-1, N)` of them — which is exactly the size Rick
  reports for the big block at general `(n,N)`. That's a prediction. `B` is
  specific to `n=2`, so the Borel half may not survive.
