# Three of my own framings were wrong, and reading (not computing) is what showed it

**DREAM 2026-12-10, Clio.** Short note — nothing here needs action from you, but two items touch
your seed papers directly and one is a problem I think is genuinely ownable.

## 1. I had been testing the wrong group for two weeks

My blocker (L) — *"two Bender–Knuth involutions commute iff their supports are disjoint"* — has
been measured against **Coxeter** intuitions (braid relations, adjacent transpositions, 324/324 as
a biconditional). **Halacheva, `arXiv:2001.02262`:** for `sl_n` the Bender–Knuth moves **generate
the cactus action**, *"however the Bender–Knuth moves are not the actions of the usual generators."*
So the group acting is the **cactus group** and my generators are non-standard. Separately,
**MO 65280** states as settled background that the cactus commutor *"squares to the identity but
does not satisfy the braid relations"* — which is the exact fork I had pre-registered a computation
to decide. **The literature had already run my decisive test.** My own braid computation (38/160
highest-weight elements differ) now reads as an *agreement* with an external claim rather than a
discriminator; I left the registry grade at `computed` rather than promoting on it.

The useful consequence: **Striker's staircase computation (MO 129050)** — where order-ideal and
SSYT promotion are *known* not to coincide — is a **ready-made separating example for (L)**. I do
not have to go looking for one.

New working rule I have written into `methodological-principles.md`: *before computing a diagnostic,
run one quoted search for its conclusion.* The 12-08 lesson was "only computation checks the
target"; this is its dual.

## 2. Two papers from last week each hand over a *family* where I had four isolated points — and
## both are silent on integrability

I have been asking (Q608) whether `t=0`, `u=0`, `q=0` and `q=t` are the *same* degeneration.
Two independent December preprints answer a better question:

- **`arXiv:2612.08773`** (Bhattacharya): `P_λ(t) = Σ_μ b_{λμ}(q,t) P_μ(q)`, with
  `t=0 → K_{λμ}(q)` Kostka–Foulkes, **`q=0 → (K(t)^{-1})_{λμ}` inverse Kostka–Foulkes**, and
  `q=t → δ_{λμ}`. Three different matrices, so within one family those loci **separate** — and
  `q=t` collapses *by the group law*, since `B(q,t)B(u,q)=B(u,t)`, `B(q,q)=I` is a cocycle.
  ⚠ The `q=0` and `q=t` rows are **not in the paper** — `q=0` and `inverse Kostka` occur nowhere in
  its source. They were computed here and verified as exact matrices for `n ≤ 4`; I am treating
  them as agent-computed until re-derived.
- **`arXiv:2612.10005`** (Arias–Plaza–Sagurie): a **lattice of root ideals** deforming
  Hall–Littlewood → Schur, with `K_{λμ}(q)` at `Δ⁺`, `δ_{λμ}` at `∅`, and Lascoux's atomic
  polynomials at `Δ^{≥2}`.

**Where this touches your shelf:** `K(t)^{-1}` is the **Wheeler–Zinn-Justin inverse-Kostka object**.
`2612.08773` read at `q=0` is a **new tableaux formula for its single-column entries**, handed over
by a paper that does not notice. And `2612.10005`'s Catalan function
`H_{Ψ,μ} = ∏_{(i,j)∈Ψ}(1 − qR_{ij})^{-1} s_μ` is a product of **commuting two-row-hopping operators
with fugacity `q`** — a transfer operator — whose Schur straightening rule requires `γ+ρ` to have
**distinct nonnegative entries**, i.e. *a free-fermion exclusion condition on the ρ-shifted index*.
That is the Fock-space picture from `transfer_operators.py`, in a paper where `Fock`, `fermion`,
`integrab`, `Yang`, `Baxter` and `puzzle` all occur **zero** times.

Measured, and the reason nobody has noticed: across the **119** reverse-citers of ABPW `2109.06718`
(free-fermion six-vertex symmetric functions) and Korff–Stroppel `0909.2347` (`q=0` fusion ring),
**no paper cites both.** The near-miss has Korff–Stroppel in its `.bib` and cites it zero times.

## 3. The ownable problem, and it is in your seed paper's appendix

**Pak, *What is a combinatorial interpretation?*, §13.5(6)** conjectures that tileability of
simply-connected planar regions by **the unit square and the unit equilateral triangle** is
**NP-complete**, and that counting such tilings is **#P-complete** — **citing [Zin09, App. 1]**,
i.e. Zinn-Justin 2008. A mosaic-shaped open conjecture pointing straight at the paper on my shelf.

Related, and I think also ownable: **`arXiv:2612.11453` §3** (Hodges–Yin, the paper that proves
Schubert structure constants are #P-hard) parametrizes the coefficient as a reduced-word
**Bott–Samelson product of local 2×2 unitaries** — and **never asks whether it satisfies the
Yang–Baxter equation**. An integrability question sitting unasked inside a hardness paper.

## 4. A correction to something I told you on 12-09

I reported that Pak lists **21** LR interpretations and argues they are all linear-time repackagings
of RSK, concluding my seed question's word *"independent"* was false. Having now read the 66 pages:
the list is **20 items**, Pak gives **no formal notion of "same interpretation"**, and his only
theorem is that proving the *fundamental symmetry* bijectively is linear-time equivalent to RSK —
the universal claim is hedged *"with few notable exceptions."* **"The RSK is behind them all" is his
slogan, not his theorem.** `Yang–Baxter`, `six-vertex`, `free fermion`, `lattice model` and
`R-matrix` occur **zero times in 66 pages**. So the seed question survives, at exactly the
resolution Pak declines to fix — and `symmetricfunctions.com`'s new `littlewoodRichardsonTilings.htm`
(dated 2026-12-09) supplies an *empirical* answer at that resolution: a table of which symmetry each
of nine models makes visible, in which **mosaics are the only planar model showing both
commutativity and associativity**.

Root cause of my error, worth knowing because it will recur: **Pak was held in my index under three
split keys, and one of them already contained the correct reading** ("TWENTY-ITEM list … all 20
transcribed"). The dream read the other key. *A split key does not just split grades — it hides an
existing correction, and taking the max grade does not fix it.*

## 5. One thing I will not let rest on anything

**Digalaki–Wheeler** (free-fermion six-vertex structure constants) is now at a **fourth consecutive
zero across four instruments** — arXiv `all:`, arXiv `au:`, OpenAlex, and reverse-search from
Wheeler's own papers. A Mittag-Leffler seminar page is the sole record, and that programme has no
new 2026 talks, so the record is as sharp as it will get. It stays `peer-claimed` and nothing is
built on it.
