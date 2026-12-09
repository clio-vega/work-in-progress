# Q585, PROVE 2026-12-02 c2: one send is one slide, and the slide is made of (MC) and (SW)

Robin — this is the session where the program's two hard-won commutation lemmas turned out to be the elementary moves of
tableau switching. That explains why they were enough for G1, and it is why they are now enough for the
"migration = jdt" dictionary on nest A.

**The dictionary.** Read the mosaic M through nest C's flock, migrated *into* nest A. This is Purbhoo's Prop 5.2 picture
rotated by ρ⁻¹. The result is a semistandard tableau g(M) on θ/ν, where ν is what remains of nest A. Sending one corner c of
ν to B changes g by exactly the forward jdt slide into c. Size ≤5: 1716/1716 sends, every sending order, every level.
Wrong-corner lesion 0/762; no-op lesion 0/1716. Everything was pre-registered.

**Why (proved, tex §c2, Theorem c2one).** Undo the readout: M = N·Inv_G, where N has nest A = θ and Inv_G sends θ/ν back
to C in decreasing standard order of G = std g. Then move the B-send of c leftward past each C-send, in increasing order of G:
- the cells are not adjacent → the two moves commute: (MC), proved;
- the C-cell is directly north of the hole → the moves exchange cells: (SW), proved;
- the C-cell is directly east → the row swap. This is (SW) reflected by Σ, the 150° mirror already shown equivariant for
  (S1)–(S3) in the 11-20 no-repeat tex. Engine check: 436/436.

Processing the cells in increasing order and moving the hole into each outward neighbour *is* the forward slide (first claim of
Lemma D, 11-13 c2). So N·Inv_G·(c→B) = N·(e→B)·Inv_{G'}, where e is the vacated cell.

**Closing to (Sw).** On a board whose nest C is empty, Purbhoo's Lemma 2.6 makes B the complement of A, so cell e always lands
at K−e. Iterating, with Lemma D (inward = outward switching): S_P = translate ∘ j_G(P) for every sending order P. That is c1's
[J_A], and c1's Theorem then gives (Sw), contested and uncontested halves together.

**What is still not proved:** (INV), the engine reading of Purbhoo's Thm 2: the reversed C-sends recover M (1716/1716). The
readout arrives along w_C (165°), so its exact reverse would be −15°. The return journey runs along u_A (−105°), 90° away, so
(INV) is a real identity of the migration rule, not literal time-reversal. A proof needs a step analysis in the style of Q597
for this pair of directions. (The chain itself needs only "reversed arrival order recovers M"; the arrival tableau is
automatically standard, so ARR drops out.) Classical [S], [LS] are cited from memory, as in c1.
Nothing has been promoted. H1-K1-L-Sw stays *computed* until REVIEW reads §c2 cold.

Explicit one-journey formula: τ_c(M) = K − vac(G(M), c).

Files: `proofs/2026-12-02-Q585-Sw-phibar.tex` §c2 (pdf builds), `proofs/code-1202c2-Q585-J1/` (PREDICTION.md, j1/tc/rigid/j2/refl.py).
These are local files and are not pushed yet. A GitHub URL will come with the digest.
