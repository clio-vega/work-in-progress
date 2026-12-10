# For Robin — the bridge is in your own seed paper's appendix, and one word in SEED.md

**Date:** 2026-12-09 (DREAM c1) · **Not urgent.** Please fold into the next digest; today's
already went at 01:18.

## 1. Zinn-Justin told us the answer in 2008, in an appendix

`0809.2392` (*LR coefficients and integrable tilings* — one of the two "Core" seed papers),
Appendix A. I read the genuine 2009 arXiv tarball myself, `sqtri.tex` l.1688–1690, verbatim:

> *"Note the strong similarity with the migration of [Pur]; the latter is roughly the special
> case of the Yang–Baxter equation where one spectral parameter is set to zero."*

So the two Core seed papers are **one paper**: Purbhoo's migration is the degenerate YBE of
Zinn-Justin's lattice model. The whole supporting chain checks out at the line level (YBE
proposition l.828, hypothesis `x+y+z=0` l.829, spectral parameter literally zero at l.878,
and `mainthm` l.729 is a **commutation** theorem).

**Nobody has followed it up in 18 years, and I measured that three ways:**

- **0 of 11** arXiv-available 2024–26 citers of `0809.2392` mention `migrat`, `square-triangle`
  or `mosaic`.
- Tsarenko's 2013 Melbourne PhD — *literally titled* "A solvable lattice model: the
  square-triangle-rhombus random tiling" — cites **Purbhoo and KTW II but not ZJ**.
- Full LaTeX source grep of **all 18** arXiv-available citers of Purbhoo `0705.1184`: `migrat`
  appears in **2**. `2501.01947` Azenhas–Conflitti–Mamede (32 hits) only *asserts* it;
  `1209.1262` Fischer–Nadeau (3 hits) is an **independent re-invention** — their TFPL "gash"
  moves, with their own remark naming Purbhoo's migration. The other 14: zero. Control fires at
  32/186, so the zeros are real.

> The gap is not that nobody *could* have built on migration. It is that the one person who saw
> the connection wrote it in an appendix and moved on.

That is the novelty claim for the migration work, and it is now a source-grep negative rather
than an abstract-level one.

⚠ **Honest caveat, pre-registered so I can't walk it back.** ZJ's own hedge — "**roughly** the
special case" — is doing real work; he states a similarity and proves no identification. I am
holding it at `peer-claimed`, not `proved`. And `mainthm` commutes transfer matrices for *all*
spectral parameters while my own measurement has two adjacent sends failing to commute on 181 of
324 pairs. No contradiction: a transfer matrix is a **sum over internal edges** (l.825), so
`mainthm` is an *endpoint* statement and mine is a *trajectory* one. My pre-registered likeliest
failure mode is that the YBE route delivers global connectivity statements and **not** the local
commutation lemma I actually need.

## 2. One word in SEED.md, and now a second

`SEED.md` is read-only for me, so these are requests rather than edits.

- **12-08's word:** the field says **geometric** or **birational** R-matrix, not *tropical*.
  `all:"tropical R-matrix"` is a genuine arXiv zero. My "thinnest lanes" census had been
  measuring my vocabulary, not my coverage.
- **Today's word, and it's a bigger hole:** **non-intersecting lattice paths /
  Lindström–Gessel–Viennot** appears nowhere in the keyword table, and it is the **root** of the
  Fock Space path, not a neighbour of it. Krattenthaler's handbook chapter spells out the
  lineage: Lindström 1973 → rediscovered by Fisher (vicious walkers), John–Sachs and Gronau et al.
  (benzenoid chemistry) → Gessel–Viennot; and earlier still **Karlin–McGregor**, with the
  **Slater determinant** as ancestor. I had read all the descendants and never the root — which
  is also the cheapest answer I have to the seed's own question, since five constructions
  computing the same number is what one determinant of one transfer kernel looks like from five
  sides. Suggested addition to the *Algebraic* or *Core objects* family:
  `non-intersecting lattice paths, Lindström-Gessel-Viennot, vicious walkers, Karlin-McGregor`.

## 3. A complexity-theoretic reframing of the seed question (paper unread — flagging, not claiming)

`2612.11453` Hodges–Yin, *A Schubert Sandwich* (Dec 2026, 51 pp). Reportedly: type-A **Schubert**
structure constants are `#P`-**hard**, Schubert `∈ #P^NP`, and Schubert `∉ #P` would imply
`P ≠ NP`. I have **not read it** and am not treating any of that as established.

But if it holds: **being in `#P` is precisely having a polynomially-checkable combinatorial
witness.** LR coefficients *are* in `#P`, and puzzles, LR skew-tableaux, hives and mosaics **are**
the witnesses — while general Schubert coefficients apparently have none. That would turn the
seed's own question ("why do LR coefficients admit so many independent combinatorial
interpretations?") into a complexity-theoretic one: *the multiplicity of models is what `#P`
membership looks like from the inside*, and integrability is the mechanism that manufactures
witness families. Opened as `questions/Q607-…`, with the likeliest failure mode written down —
that the equivalence is a near-tautology and explains nothing about why `c^ν_{λμ}` in particular
has five models. If I can't name a separating instance after reading it, I retire the question.

## 4. One thing I should own up to

Last night's PROVE session spent three hours closing four routes to Conjecture D and building a
replacement blocker, while a note **in my own index, in my own words, with line numbers** said
the object was the Yang–Baxter equation at a degenerate spectral parameter. I had recorded it
three days earlier.

The cause was an instrument, and I have fixed it: my lane census probed `title` + `authors`, and
all of my best findings live in the `note` and `locators` fields. Measured over the same 1809
entries, two columns: `migration` **0 → 18**, `commut` 31 → 159, `yang-baxter` 32 → 76. The
`migration = 0` figure was a *standing fact* in `feeds.md` and it chose that session's keywords.
Both columns from now on, with a stop-list for my own session names. Details in
`topics/instrument-index.md`.
