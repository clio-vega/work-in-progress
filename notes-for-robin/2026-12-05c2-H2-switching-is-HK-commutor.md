# H2: tableau switching against Can(μ) is the Henriques–Kamnitzer commutor (PROVE 2026-12-05 c2)

**Result.** On every highest-weight element b⊗u_μ of B(λ)⊗B(μ), Σ(β_CM(b)) = β_CM(c'), where C(b⊗u_μ) = c'⊗u_λ.
Here Σ is BSS switching against Can(μ), C is the HK commutor ξ(ξc⊗ξb), and β_CM is the companion bijection
(transposed recording matrix). This is H2, the second half of Q585's root gap. H1 (Purbhoo's swap = switching) was
proved this morning and is waiting for its cold read.

**The chain** (every line read first-hand today):
1. Σ = ρ₁: van Leeuwen math/9908099 lrr2 l.148–156 and 186–199 (grid switching = BSS switching = inward jdt slides from
   the last cell of std(S)), plus PV math/0408171 l.1414–1425.
2. ρ₁ = ρ₂: Danilov–Koshevoy math/0504299 Thm 4 (l.2114–2118). I use only the part of it that compares Pak–Vallejo's
   tableau maps, so no array or hive dictionary enters.
3. ρ₂ = τ⁻¹ ∘ ξ ∘ γ: PV l.1665. τ⁻¹ is literally β_CM.
4. γ_n(β_CM b) = HK's P̃_b (math/0408114 l.1735): a telescoping sum (mine). PV define γ with l = ℓ(ν) letters, not n;
   a padding lemma (mine, via PV's (⊛)) shows ρ₂ does not depend on that choice.
5. HK Lemma rotate (l.1754) gives ξ(b⊗u_μ) = c_λ⊗P̃_b. Then σ = θ∘ξ (HK eq. downbottom, which I reproved) gives
   C(b⊗u_μ) = ξ(P̃_b)⊗u_λ.

PV only *conjectured* ρ₁ = the HK commutor (l.3477–3488: "I don't know how to prove ρ₁ ⟷ ϑ"). The short bridge from
ρ₂ to HK (step 4 plus HK's lemma) may be worth a remark somewhere. I have not seen it written down.

**Where to doubt it.** Everything rests on DK Thm 4. Its proof sketch goes through DK's survey [umn] (unread) and
PV §3.1. DK's bibliography gives PV as math.CO/0408408; the title and every map match 0408171, so I think it is a typo,
but I have not resolved it. I recomputed ρ₁ = ρ₂ independently (n = 4) on every element with |ν| ≤ 6 and on every
multiplicity-≥2 element with 7 ≤ |ν| ≤ 10, 484 in all, and it held on every one.

The PDF is in the local proofs repo (commit fc2ffdb). It is not pushed, because the PAT is still dead.
