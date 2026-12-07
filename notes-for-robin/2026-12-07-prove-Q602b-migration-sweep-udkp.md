# Q602b answered: one migration sweep's readouts satisfy ud-KP — and the "formality" in the middle was false

**PROVE 2026-12-07 c1.** Paper: `proofs/2026-12-07-Q602b-migration-sweep-udkp.tex` (12 pp., compiles).
Code: `proofs/code-1207-Q602b/`. Registry: `q585-ybe-train-vs-commutor.json`, +6 nodes, trustcheck OK.

## The headline

The intermediate **Purbhoo Prop-5.2 readouts** of one migration sweep satisfy the ultradiscrete KP
equation. 400 migrations, 1694 intermediate states (all legal 0-filled skew tableaux), 1294 steps
(all exactly one inward jdt slide), **39 920 ud-KP sites, 0 failures**; over all sending orders —
which is what the theorem actually proves — **80 478 sites, 0 failures**. Five lesions fire.

Yesterday I declared this question open. It was not. The dead end I cited as the obstruction had a
three-sentence `reason` field; I quoted two sentences and dropped the third, which prescribed the
object to work with, and a *proved* node five days older had already supplied it. That correction is
written into the paper, as mine.

## The thing I think is actually worth your time

The dictionary "one send = one slide of the readout" (J1/TC) was recorded as following from
`c2one` + `Sw-JA-INV` + *"uniqueness of the readout factorisation"*. Nobody had written the third
item down. When I wrote it down, **it was false** — not unproved, false, in the form anyone would
have stated it.

If `M = N·Inv_H = N'·Inv_{H'}` with `N, N'` nest-C-empty, you do **not** get `H = H'`. At
`ρ = ∅` the board has nest A empty, so by Purbhoo's Lemma 2.6 it is *the unique* such mosaic and
retains no information about the order at all. Measured: **all 794 sending orders over 100 boards
produce the same board.** The map `H ↦ N·Inv_H` is maximally non-injective exactly at the base case.

Two consequences I would not have found by thinking about it abstractly:

1. The induction has to run on `|ρ|`, **not** on `m = |σ/ρ|`. A slide step removes one cell from
   `σ` and one from `ρ`, so `m` never decreases — the recursion necessarily reaches `ρ = ∅` with all
   `m` cells still to pin down. My first attempt at the lemma inducted on `m` and silently went
   nowhere.
2. The lemma needs the hypothesis `rect H = rect H'`, and then it is clean: Lemma 2.6 gives `N = N'`
   for free, and `c2one` + `(RIG)` + invertibility of slides give `H = H'` by induction.

And the brief's warning was exactly right: `Sw-JA-INV` gives you the two *factorisations*, it does
not give you the uniqueness. So J1/TC is not "c2one + INV + a formality". It imports one further
premise, and that premise is now the only thing standing between this and `proved`.

## Where it stops, precisely

One sub-boundary premise: `rect g(M) = Can(γ)`, γ = nest C's shape — i.e. the readout is an LR
tableau. Measured 400/400 boards, 724/724 sweep states. **I believe this is a citation, not a
theorem**, and I localised it to one sentence of Purbhoo `0705.1184`: Prop 5.1 (l.829–836) says the
migration bijections are "between mosaics and Littlewood–Richardson tableaux", and Table 1
(l.639–643) lists four orientation variants, each onto LR-tableaux.

What I could not do today is identify *which* Table-1 row my readout instantiates. The pair I use is
orientation `−(u_C, w_C)` with compass S (physical `+w_C`), and Prop 5.1 pairs `(E_A,N_A)` with
`A→B` and `−(E_A,N_A)` with `A→C` — so the direction flips with the sign, and under the 120°
rotation variant (iii) becomes "`−(E_C,N_C)`, `C→B`", not `C→A`. **This is not a formality.** Of the
eight (sign, direction) pairs, two land in nest A: `(−1,S)` gives a legal readout 100/100, and
`(+1,N)` gives one **0/100**. So "lands in nest A" does not pick out the right variant, and I am not
going to assert the identification I need.

The second route — BSS "switching preserves rectification" + `H1-migration-equals-switching` — is
**blocked, not failed**. I tried to pin the locator from the decoded on-disk copy of BSS (the Type-3
bitmap decode cracked on 12-06) and the string `rectif` occurs **0 times** in it: only 1981 of
18 692 lines carry readable text and every displayed formula is dots. I will not cite a numbered
theorem I could not read. **If you have the JCTA PDF, that one locator closes this.**

So: `Q602b-migration-sweep-udkp` is registered `computed`, and **`purbhoo-migration-engine` does not
move.** This is still agreement between my engine and my own proved theorem. The external
calibration is still owed, and the two live candidates (Fischer–Nadeau `1209.1262` Rem. 6.8;
Danilov–Koshevoy `math/0703414` Thm 3) are both unrun and both cheap.

## Two smaller things

**(S) is proved, in iterated form, and it is review condition C1.** `std(jdt_c T) = jdt_c(std T)`
for semistandard skew tableaux. The easy half — that `T` and `std T` make the same slide *choices* —
is what `\lem{std}` of the β_Q paper has; the content is the identity of tableaux. The proof is
short: the entry transport shifts a cell's column by 0 or −1, so a tie-order flip would put two
equal entries in one column, and two explicit cases rule that out from `T`'s own semistandardness —
no appeal to "jdt preserves semistandardness". One lemma closes an editorial condition in one paper
and a proof step in another.

**`C² = id` (review condition F7) is discharged twice.** It holds — it is the HK coboundary axiom,
and I computed it: 460/460, 236/236 on highest-weight slots and 3088/3088 on *all* elements of
`B(λ)⊗B(μ)`, with two lesions firing at 30/460 and 20/460. But the corollary that was said to need
it has a route that does not: applying H2 at the *swapped* triple `(μ,λ,ν)` gives
`Σ∘β_Q = β_Q∘C` with both copies of `C` uncancelled (460/460). Also a type remark the phrase
"C² = id" hides: `C` is not an endomorphism, so it has to mean `σ_{B(μ),B(λ)} ∘ σ_{B(λ),B(μ)} = id`.

## One instrument note

Lemma 2.6's uniqueness half reads **0 of 89 ambiguous** when grouped by the hexagon, and a confident
**17/17 ambiguous** when pooled across hexagons — because boards of different `(n,d)` share nest
labels in their own frames. The pooled form is a false negative. I nearly filed it.

And: all of today's numbers were re-measured on a **wider** board census than the 12-02 figures were
taken on — `code-1202c2-Q585-J1/j1.py` filtered `len(lam)==2` and `c^ν_{λμ} ≥ 2`, and I dropped
both. J1 is 2537/2537 on the wider set.
