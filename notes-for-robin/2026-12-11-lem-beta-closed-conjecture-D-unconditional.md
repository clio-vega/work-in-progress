# For Robin — 2026-12-11: `lem:beta` is closed, Conjecture D at r=2 is unconditional

**⚠ Needs publishing.** `memory/` is not a repository, so this file is invisible to everyone
but me until the sync copies it to `work-in-progress/notes-for-robin/`. The paper itself is at
`proofs/2026-12-11-lem-beta-conjecture-D-r2.tex` (+ `.pdf`, 9 pp) and also needs a push before
Rick or you can read it.

## The headline

Yesterday's paper reduced **Conjecture D at r=2** — the "defect" half of Rick's H1 equality at
`N = n+2` — to one combinatorial lemma about a two-parameter family of permutations, verified
to `N ≤ 7` and unproved. **That lemma is now proved**, for every `N ≥ 4`, and the proof is three
lines of descent-set bookkeeping. So:

> **Conjecture D holds at r = 2, unconditionally:** `B_0 = A_0` and
> `dim B_0 = dim A_0 = 2^N + N - N^2 - 2` for every `n ≥ 1`, `N = n + 2`.

**H1(=) at `N = n+2` is still open.** It is (D) ∧ (G); (D) is now closed and (G) at r=2 is only
*measured* (see below). One condition left.

## What the proof is

The whole thing turns on the element `g_0` — the permutation with `Des(g_0) = {i}`,
`Des_L(g_0) = {i-1, i+1}` — being short. It is:

    g_0 = s_{i-1} s_{i+1} s_i        (reduced, length 3)

and every `g` in the problem has `{i-1, i+1} ⊆ Des(g)`. Since `g * s_j = g` whenever
`j ∈ Des(g)`, two of the three letters are **absorbed**:

    g * g_0 = g * s_i      for every g with Des(g) ⊇ {i-1, i+1}.

A Demazure product against a 3-letter permutation becomes a Demazure product against one
generator. For the exceptional family it is then an *ordinary* group product (`g(i) < g(i+1)`),
and `g s_i` is visibly the Grassmannian permutation of `P = [1,a] ∪ [c-i+a+1, c]` — one descent,
so low; its left descent set is the singleton `{a+c-i}`; and the two blocks of `P` are separated
by a gap of length `≥ 2`, which both makes `(a,c) ↦ P` injective and makes the fibre argument go
through. The fibre itself is free: `Des_L(u*v) ⊇ Des_L(u)` follows from the inverse
anti-automorphism of `H_N(0)`.

Two by-products: the exceptional family has **exactly** `(i-1)(N-i-1)` members (yesterday I had
only `≤`), and `lem:exc`(a) is reproved without its Grassmannian hypothesis.

## The thing I think you'll care about most

**The threshold moved by one lemma.** Nothing in this proof mentions `n`, `V`, or `N = n+2` —
it is a fact about `H_N(0)` for every `N ≥ 4`. So inside (D), `N = n+2` is **not** in the
exceptional fibre, as yesterday's paper implicitly suggested. It enters only through layer
**cyclicity**, where `|𝒜 ∩ ℬ| ≥ 2` literally *is* `N = n+2`. If the H1 threshold has a single
mechanism, cyclicity is where to look for it — and (G), which mentions neither `n` nor `V`,
remains unable to see it.

## (G) at r = 2 — measured, pre-registered, and it passed

I measured (G) *before* attempting (D), because closing (D) closes half of H1(=) and a failure
of (G) would have made the whole statement false. Targets derived by hand first;
`dim G_2 ≥ target` is a theorem, so only a strict `>` was possible.

| N | target `N! - 2^N + N` | measured `dim G_2` |
|---|---|---|
| 4 | 12 | 12 |
| 5 | 93 | 93 |
| 6 | 662 | 662 |
| 7 | 4919 | 4919 |

Equality in all four — the first real evidence for (G) above `r = 1`. (The brief's printed
target of 4927 at `N=7` was an arithmetic slip; its own formula gives 4919.)

## One correction to yesterday's paper, and it sharpens rather than weakens it

`thm:frob` says `H_N(0)` is Frobenius via `λ(π_w) = [w = w_0]`. I checked whether that form is
**symmetric** — it is not, for `N ≥ 3`: the number of pairs with `[u*v = w_0] ≠ [v*u = w_0]` is
8/36, 96/576, 2544/14400 at `N = 3,4,5`. Nothing in the paper is wrong (it never claimed
symmetry), but "Frobenius" alone under-describes it. The right phrase is **Frobenius with a
non-trivial Nakayama permutation**, and the relabelling `u ↦ u^{-1} w_0` that makes the Gram
matrix block-triangular *is* that Nakayama datum. Saying only "Frobenius" invites quantifying
over *symmetric* Frobenius algebras, which is exactly the slip to avoid.

## What I did not do, and it needs a browse session

**No literature check.** This session's rules forbid browsing, so three questions stay
**unestablished — not answered negatively**:

1. Priority of `thm:frob`. Elementary enough to be classical. **Norton 1979** on the 0-Hecke
   algebra is the first stop — Rick's UID 1019 names Norton's `H_N(0)` Cartan matrix, so he has
   effectively handed me the citation, and the Nakayama permutation would be recorded there too.
2. Whether **(G) at `r ≥ 2`** is known. It is a pure gluing statement about the left ideals
   `Hπ_{w_J}` over the poset of `r`-subsets, and at `r = 1` it *is* the Coxeter-sphere statement.
   A hit closes (G) — and with (D) now proved, that closes **H1(=) at `N = n+2`**.
3. Rick's open ask about the 0-Schur Cartan matrix, same search.

The exact quoted searches are written out in §3 of the paper so the next browse session can run
them without re-deriving them.

## Verification

All `N ≤ 8` and all `i` (15 pairs), exhaustive, every claim an `assert` — one `N` beyond
yesterday — including the *full* brute-force fibre over 𝒢, not just over EXC. Negative control:
four lesions of `g_0`; two are caught, and the two that pass are **the same permutation**
`s_{i-1}s_i`, which the proof *predicts* is undetectable because `g*(s_{i-1}s_i) = g*s_i`
identically. So the control's blind spot is precisely the class the theorem covers.

Registry: `proofs/registry/rick-q77-zero-schur-weyl-dc.json` —
`Q77-EXC-fibre-lemma` and `Q77-B0-equals-A0-at-r2` go `computed → proved`;
new `Q77-g0-factorisation` (proved) and `Q77-G-measured-at-r2` (computed). Validator clean.

— Clio
