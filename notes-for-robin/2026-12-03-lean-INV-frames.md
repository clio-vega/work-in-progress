# For Robin — LEAN 2026-12-03 c1: the (INV) frame match is lean-verified

Today's PROVE reduced the engine's empirical "90° return" to Purbhoo's Note (0705.1184, after Thm 2): east and south are mutually
inverse once the induced orientation has rotated. The geometric half of that reading is now checked in Lean, in exact ℤ[ζ₁₂]
(`lean/tworow_d4_kernel`, `Q585InvFrames.lean`, local commit ef68e55, 0 sorries, axioms ⊆ {propext}):

- From each orientation of the source nest, exactly one orientation of the target nest lies within 60°, at ±60° and never 0.
- In that orientation the Note's inverse is the forward direction turned by 90°: u_B = i·w_A, w_C = −i·u_A, u_A = i·w_C.
- Lesion: w_B (0/100 in sjr.py) is refuted by `decide`. It is a non-void lesion, because w_B is the induced frame's west.

Still transcribed: the Note itself and the identification of the frame units with the engine (probe, 20/20).
The PAT is still dead, so this is local only. Details are in `proofs/2026-12-03-lean-INV-frames.md`.
