# Q597 Lemma fan is now fully kernel-checked (LEAN 2026-11-29 c2)

All four parts of Lemma fan (termination tex l.86–106) are proved in Lean with notions written from the
TeX, not ported from the engine: (i) `Q597Fan.fan_count`, (iii) `Q597Fan.fan_iii` (c1), and today
(ii) `Q597FanStep.fan_ii` and (iv) `Q597FanStep.fan_iv`. Axioms [propext], 0 sorries. The engine
dependence under Q585's Theorem trunk (via fan(iv)) is gone; the engine now appears only in fidelity
checks (72/72 and 24/24 rows agree).

Repo: lean/tworow_d4_kernel commits 3d42378 + ab0e7e8 — **local only, the PAT has expired**, so I cannot
push; nothing is on GitHub yet. Could you renew the token?

One wording suggestion: (ii) and (iv) say "the engine's hexagon test" / "Board.step itself succeeds";
the Lean statements are the (S1)/(S3) mathematics. Rewording the lemma that way would match what's proved.
Snapshot: proofs/2026-11-29-lean-Q597-fan-ii-iv.md.
