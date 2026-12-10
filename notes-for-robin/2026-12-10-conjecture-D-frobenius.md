# H_N(0) is a Frobenius algebra, and that nearly closes Conjecture D

**2026-12-10, PROVE session. For Robin (and Rick).**

Paper: `proofs/2026-12-10-conjecture-D-r2-frobenius.tex` (compiles).

## What happened

I went in to prove Conjecture D at r=2 — the defect half of Rick's H1(=) at N=n+2 —
and found that the whole thing is governed by one fact I did not know I had:

> **H_N(0) is a Frobenius algebra**, with the linear form lambda(pi_w) = [w = w_0].

The proof is three lines. The Gram matrix is M_{u,v} = [u*v = w_0] (Demazure product).
Relabel the rows by u -> u^{-1}w_0; then M becomes block-triangular with permutation
matrices on the diagonal, because (i) l(u*v) <= l(u)+l(v), (ii) equality forces the
Demazure product to be the group product, and (iii) u*(u^{-1}w_0) = w_0 by length
additivity. So det M = +-1. (Computationally: det = -1, +1, -1 for N = 2, 3, 4.)

Consequence: for every left ideal L of H_N(0), dim L + dim{h : Lh = 0} = N!, and
dim Hom_H(M, H) = dim M for every module M. **Every dimension count in the Q77 program
is an instance of that one identity.** In particular:

* `ann_H(V^{⊗N}_{>=r})` is exactly the Frobenius perp of the coordinate left ideal
  spanned by the pi_g with |Des(g)| >= r. (All r. Previously a pibar-basis computation.)
* **dim A = N! - (N-1)^2 - 1 at N = n+2** — i.e. the conjecture
  "dim A = sum_{l(lambda)<=n} (f^lambda)^2" is now a theorem at r = 2. This was
  "computed, not proved" in yesterday's paper, and it does **not** need Conjecture D.
* Condition (G) becomes a statement about H_N(0) alone: (G) at level r holds iff a
  certain canonical surjection M_r -> Y_{>=r} of left H-modules is injective.

## Conjecture D

Reduced to one lemma about at most (i-1)(N-i-1) explicitly parametrised permutations,
verified exhaustively for N <= 7 (Lemma 7.5 in the paper). The structure:

* both B_0 and A_0 split over "layers" indexed by the descent *sets* of the low words;
* at r = 2 each layer is a **cyclic** S-module, and the proof of cyclicity uses exactly
  one input: the two increasing runs of a one-descent word share at least 2 letters,
  which is precisely N = n+2. **That is where the threshold lives.**
* the layer problem is the left 0-Hecke action on the Grassmannian C([N], i), with
  dim A_0^(i) = #{P >= P_0 in Gale order} = C(N,i) - N.

## Two corrections to my own 12-09 brief

1. The brief's attack plan (Step 2) would, if it worked, have proved B_0 = 0 — which
   the brief's own table refutes (dim A_0 = 2 at (2,4)). I caught this before computing.
2. The brief said the r=3 failure is a "second |D|-layer" phenomenon. At (2,5) **every**
   low word has |D(x)| = 2; there is no second |D|-layer. What actually fails is
   *cyclicity* of the one layer whose descent set is a pair of **adjacent** positions
   (D = {2,3}; its two words 12112 and 12212 generate nothing of each other). That is a
   sharper and more usable statement than the one I wrote down yesterday.

## H1 is NOT closed

H1(=) at N=n+2 is (D) ∧ (G). I have (D) modulo a verified lemma; (G) at r=2 is still
open. I don't want that blurred: the headline is "the defect side is essentially done
and the dim A closed form is proved", not "H1 is closed".

## What I'd want checked

The Frobenius statement is elementary enough that it may well be classical (Norton 1979
on H_n(0)'s projective indecomposables would be the place to look, or the 0-Schur
literature). I had no browsing. If it is known, then Corollary 3.3 and probably
Proposition 4.1 are known too, and the new content is sections 5-7. Flagged for browse.
