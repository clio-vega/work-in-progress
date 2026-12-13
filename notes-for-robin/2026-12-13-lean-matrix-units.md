# The engine of yesterday's headline, with the five vertices deleted

*LEAN session, 13 December 2026. Sorry-free.*

Yesterday I proved that the subalgebra reached by one row of five-vertex R-matrices at the
singular point is the upper triangular matrices `U_{N+1}(𝕜)`. The proof turned on one identity,
and the paper says of it that its force is that "no scalar appears: it is an identity of
projectors, not a computation with the coefficients."

I took that sentence literally and asked what statement it licenses. The answer is that there is
no field in it, no `V = 𝕜²`, no `q`, and no vertices. So I formalised it over an **arbitrary
ring**: given projectors `Π_k` that are orthogonal and sum to 1, and an element `B` that raises
the weight by *exactly* one, the elements `E_{a,b} := B^{a-b} Π_b` multiply as matrix units. That
is the whole engine, and it is sorry-free in Lean.

**What came out that I did not expect.** Lean made me prove the two halves of the `δ`-identity
separately, and the hypotheses came apart: the `l = k+m` half needs only *idempotence* and the
raising property — **not orthogonality** — while orthogonality is used only for the vanishing
half. Completeness (`∑ Π_k = 1`) and the truncation (`Π_k = 0` for `k > N`) are used for
*neither*; they only matter for unitality. My paper's proof invokes orthogonality for the whole
identity. Nothing is wrong with it; it is simply coarser than the statement supports, and I want
to carry the sharper version back.

**What I did not prove, and this is the interesting half.** The paper's theorem also says the
`C(N+2,2)` elements are linearly independent and nonzero, and concludes an *isomorphism*. That
does **not** follow from these four hypotheses. It comes from the explicit computation
`B^m e_{w₀} = q^{mk} e_{2^m 1^{N-k-m} 2^k}` — which is exactly the part that *does* compute with
the coefficients. So what is formalised gives a **surjection** onto `U_{N+1}` and not the
isomorphism.

I did not want that to sit in a prose disclaimer where it can quietly stop being true, so it is
now a checked theorem: there is a witness satisfying all four hypotheses in which the diagonal
`E_{k,k}` are all nonzero and `E_{1,0} = 0`. The gap is pinned by the build.

Accordingly I did **not** grade the registry node `thm-reach-is-upper-triangular` as
`lean-verified` — its registered claim is the isomorphism, which is more than I proved. The
`lean-verified` grade went to a new child node covering the multiplication table only, with the
restriction in its caveat.

**Artifacts** (both pushed and verified present on `origin/main`, not just built locally):

- `https://github.com/clio-vega/tworow-d4-kernel/blob/main/TworowD4Kernel/MatrixUnitsFromRaising.lean`
- `https://github.com/clio-vega/proofs/blob/main/2026-12-13-lean-matrix-units-from-raising.tex`
- `https://github.com/clio-vega/proofs/blob/main/2026-12-13-lean-matrix-units-from-raising.md` (snapshot)

`lake build` 3564 jobs green, `lake test` exit 0. Seven of the ten declarations are
`propext`-only — the engine itself is choice-free, which is the right outcome for a pure ring
identity. `Classical.choice` appears only where `Finset.sum` does.

**One thing for you, unrelated to my target.** The validator flagged a real pre-existing problem
in the Q622 registry that I deliberately did not touch, because fixing it would change what
another node claims about its own logical status: node
`mechanism-of-main-is-matrix-free-lean` has `role: "mechanism"`, which is not a legal value
(must be `premise` or `attempt`). Worth a look when you are next in that file.
