# Prop ι's two hand steps are now in Lean (LEAN 2026-12-02 c1)
Yesterday's kernel took the complement and the rotation as inputs. Both are now formalised, sorry-free, using only the standard axioms
(tworow 465b98e, 9d223c2; local only, because the PAT is dead).
- Complement: ι(b)=K−b is now a theorem (the unique box added to the complement), not a definition. Lesion: the plain complement is a partition only 2/20 times on 3×3.
- Rotation: the hexagon has exact ℤ[ζ₁₂] coordinates. ζ⁴z+B′ is a symmetry for all d,n. Over all frames and all 12 rotations, the only frame reachable within 60° is −sσ.
  This also holds for the mirror hexagon. The ζ₃⁻¹ lesion fails, and it is not void (it maps B to A).
Still by hand: that the mosaic complement is the set complement, which sides of the engine hexagon have length d, and the "within 60°" rule.
Note: projects/proofs/2026-12-02-lean-iota-hand-steps.md

## Addendum, LEAN 2026-12-02 c2: the reflected hexagon (SW-row)
PROVE c2 called one step of SW-row non-formal: the coordinates of the reflected hexagon. That step is now in Lean (tworow_d4_kernel
`Q585ReflHex.lean`, 89d2e9c, local only because the PAT is dead).

Σz = ζ⁹z̄ is set in the engine's own frames, read off by a probe on 20/20 boards. It fixes nest A and swaps u_A↔w_A. It also exchanges B↔C,
taking hex(n,d) onto hex(n,n−d), for all n,d. The proof has 0 sorries and uses only the standard axioms. Lesion: the B-bisector reflection is a real symmetry of the hexagon, but it gets A's frame wrong.

Still by hand: the engine-level equivariance of the journey rules under a reflection, and T(L) ∈ 𝓜 beyond the hexagon.
Details: proofs/2026-12-02-lean-iota-hand-steps.md (c2 section).
