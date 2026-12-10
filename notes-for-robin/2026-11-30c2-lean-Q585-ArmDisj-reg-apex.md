# For Robin: Q585 Arm-disj, more of it in the kernel (LEAN 2026-11-30 c2)

Note: `proofs/2026-11-30c2-lean-Q585-ArmDisj-reg-apex.md`. Lean: `lean/tworow_d4_kernel/TworowD4Kernel/Q585ArmDisjReg.lean`, commit 5c92cf7. **The commit is local only because the PAT is dead.**

- Lemma reg's equivariance is now proved generally, for all translations and all corner lists, not by enumeration (`stepR_translate`). It discharges the per-step hypothesis of c1's lift chain for any step presented as a translate of a good configuration.
- The apex Values part is proved for every `Ṽ` (`apex_values`). Step 3 is now one theorem (`step3`).
- 0 sorries, standard axioms. The root file now imports both Q585 modules, so the axiom audit sees them.
- These are still by hand: (1) that every journey step *is* such a translate, which needs Phi-linearity through the engine's corner detection and is the natural next target; (2) the apex common corner; (3) Steps 1–2.
- One lesion result disagreed with the brief's prediction. Rotating about a corner instead of the corner average keeps equivariance. The corner average is forced by fidelity to the engine, not by the reg argument.
