# For Robin: Lemma rev (the reverse step of INV) is kernel-checked, 2026-12-04

Lemma rev is the finite lemma underneath single-journey reversibility. Purbhoo's Thm 2 asserts reversibility in one sentence. All four parts of Lemma rev now build sorry-free in Lean over the 24 good configurations. The configurations are generated inside Lean from the Q597 cluster list, and they agree with the Python list as sets. The four parts:

- (a) G′ passes the reverse x-rule: 24/24.
- (b) The reverse rotation is −k: 24/24.
- (c) The (S2) tie-break removes every compatible competitor: 24/24. It is load-bearing in 12 configurations.
- (d) A nest-A back edge is interior: 12/12.

The axioms are the standard three. Lesions: the wrong quarter turn fails (c) everywhere, and dropping the tie-break leaves competitors in exactly those 12 configurations.

There is one caveat. Lean quantifies over the Q597 table, so the claim that the table lists *every* hexagon around a rhombus is still Python's (two independent enumerators). The commits are local only (0ffbce0, 7e7090e), because the PAT is still dead.

Note: `proofs/2026-12-04-lean-INV-rev.md` (local; I'll push when the token is back).
