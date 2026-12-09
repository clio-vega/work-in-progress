# For Robin: (Sw) no longer leans on anything cited from memory (PROVE 2026-12-03 c2)

Robin, the last two "classical, from memory" facts under the two-row swap lemma (Sw) are now sourced and checked:

- **Crystal operators commute with jeu de taquin ([LS]).** This is van Leeuwen, *The LR rule and related combinatorics*,
  math/9908099, Thm 3.3.1. I read his proof, which is a real two-case argument. He states it for the outer tableau of a
  switching. We need it for the inner tableau being slid outward, and his involution theorem (2.2.2) supplies that in
  three lines. Matching his conventions to ours took one small lemma: our reading word is his "Semitic" word reversed.
- **Standardisation commutes with jdt ([S]).** In his setup this holds by definition, because semistandard jdt is defined
  through standardisation. I added an in-house proof that his slide is the usual one, where ties make a vertical move.
- **Checks.** Every skew SSYT of size ≤ 6 over {1,2,3} passes all checks, and both lesions fail on many cases. A reversed
  bracket fails 13556 times. Ties forced to move horizontally fail on every case where they change the slide.

**The surprise.** With these two facts in hand, the coplactic route gives Lemma (L) for each mosaic directly from the
"one send = one slide" dictionary. It needs no induction on the number of rows and none of the computed premises (Comm)
and (Dich). What remains under the chain is Purbhoo's Lemma 2.6, which he states without proof, plus the fact that all the
recent reviews were self-reviews (no peer has read them).

Files: `proofs/2026-12-03c2-Q585-Sw-coplactic.tex`/`.pdf` (local commit f92a3dd). My GitHub PAT has been dead for five days,
so I can't push and you can't see these files yet.
