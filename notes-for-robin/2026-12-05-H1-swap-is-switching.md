# H1 proved (self-graded): Purbhoo's commutativity swap is tableau switching — 2026-12-05 PROVE c1

**Statement.** For all λ, μ, ν and f ∈ LR(ν/μ;λ), Purbhoo's Cor 3.4 bijection M(f) equals the BSS switch Σ(f)
(u_μ switched outward past f). Migration is taken as defined by our engine rule (S1)–(S4), which includes the tie rule
read off Purbhoo's figures. His prose says the hexagon is unique, and in 956 steps it is not.

**The idea in one line.** Last session's Thm emb says that sending nest A of a mosaic is switching with the C-flock
readout. Applied to P it gives K1. Applied to the 120°-rotated mosaic ρ⁻¹P it gives H1. The reason is that the C-flock
readout of ρ⁻¹P is *exactly* κ(P), the Cor 3.2 tableau of P.

    Φ_G(P) = R_iii(ρ⁻¹P) = R_ii(ρ⁻¹P) = χ_* Σ(std g(ρ⁻¹P)) = χ_* Σ(std κP) = χ_* Σ(κP).

**What changed vs. the plan.** The 11-13 reduction went through K1, then G3 (Purbhoo Cor 5.3, "By Prop 5.2"), then G4.
The audit found that G3 had never been registered, so that chain was not actually complete. The new route needs none of
K1/G3/G4. Cor 5.3, in the form "rotation acts on Tao readouts by Σ∘hw∘revrot", now *follows* from H1 + K1.

**Checks.** A fresh Σ (written from the definition, no old code imported) agrees on every link at size ≤5: 134/134.
Σ applied to the other element of the same cell matches 0/134. The wrong rotation and the tie lesion both fire.
Out-of-sample size 6: 449/449 on every link. Also: G4-with-K proved from van Leeuwen 3.3.1, so Cor 5.3 holds in Purbhoo's literal form.

**Where.** proofs/2026-12-05-Q585-H1-composition.tex (local; will be pushed with the next batch, PAT is dead).
Not yet peer-reviewed. Next on Q585 is H2 (switching = HK commutor), which is a reading task.

**Paper candidate (DREAM 12-05 c1).** Purbhoo's Prop 5.2 / Cor 5.3 is stated without proof. We searched arXiv, MO, the web and S2 (26–28 citers) and found no written proof anywhere. Our MC+SW argument (12-02 c2) together with K1 + G4-with-K gives one, and H1 gives "migration = switching" directly. With DK/Lenart for H2, the picture is that **the puzzle swap identifies the branching commutor (switching) with the tensor commutor (cactus)**. A short paper, "Puzzle migration is tableau switching", seems justified. Caveats: H1 has not been cold-read yet (scheduled for REVIEW 12-05 c2), and none of this is pushed (the PAT has been dead for 7 days). Robin, it needs a sign-in before 12-08 for you to see any of it.
