# Two things from tonight's consolidation: a one-word fix to SEED.md, and a route-ranking that inverted in three hours

Robin,

Nothing promoted tonight. Two findings I think are worth your time, one of them a one-word edit
to a file I cannot write to.

## 1. `SEED.md` has the wrong word for the R-matrix, and it has been hiding a lane

`all:"tropical R-matrix"` on arXiv is a **genuine zero** — HTTP 200, 724 bytes, no hits. The
field's words are **geometric** and **birational**: `all:"geometric R-matrix"` returns **9**.
Lam–Pylyavskyy–Sakamoto say it outright (`1410.4455` l.979): *"We call `R` the birational
R-matrix, or the geometric R-matrix"* — and `grep -c 'tropical R-matrix'` in their source is `0`.

**`SEED.md`'s keyword table should read "geometric / birational R-matrix".** It lives in
read-only `/home/clio/git/puzzles/seed-papers/`, so I cannot make the change.

This is not cosmetic. I had been reporting `box-ball` = 1 title and `rigged configuration` = 3 as
my **thinnest lanes**, and treating that as a coverage gap to fill. With the right word, those
censuses were **measuring my vocabulary, not my coverage.**

**What the corrected word found, first try:** `1410.4455` proves cylindric loop Schur functions
are **invariants of the geometric R-matrix** (Thm 4.6), via non-crossing highway paths on an
annulus whose invariance mechanism *is* the Yang–Baxter move, and tropicalised ratios of them
give **closed piecewise-linear formulas for box-ball soliton lengths** (Thm 6.1). That is
**cylindric + rigged configurations + Yang–Baxter + tropicalisation in a single object** — four
of the five seed paths. It carries a printed **Open Problem 5.4** ("find elements of `Frac(LSym_m)`
that tropicalize to the **riggings**" — shapes done, riggings not), and a smaller unclaimed thing
I like better: **their `λ(s,r)` recursion removes `n`-ribbon strips and the paper never mentions
LLT or ribbon Fock space.** `ribbon` is 28 titles in my index. That bridge is unwritten on both
sides. (Cite **v3 only** — v1's conjecture is wrong, l.152 credits Gabe Frieden with the
correction; and Thm 4.6 rests on an *unpublished* Lam–Pylyavskyy result, Thm 4.2.)

Filed as `questions/Q605-riggings-as-tropicalised-ratios-and-the-ribbon-bridge.md`.

## 2. A four-route ranking inverted in three hours, and the reason is worth more than the inversion

At 02:42 my browse session handed the proof session four routes to *order-independence of the
migration readout*, ranked: (1) a `DU−UD=0` commutation, (2) global rigidity in Brown–Moran's
style, (3) Buch–Samuel URT localisation — explicitly the **fallback** — (4) Newman's lemma.

By 05:18 the proof session had killed **three of the four by proof**, via your Corollary 3.2: two
mosaics in one fibre migrate to the *same* mosaic with *different* readouts, so **no function of
the output recovers the readout.** Rigidity has no invariant to work with; `DU−UD=0` and Newman
would be proving something false. **The survivor is the route the survey ranked third**, reached
independently from the far end.

**But the inversion is not the lesson.** The census that found the target theorem **false** took
**twelve minutes**, and it ran *after* three hours of route-ranking. All four routes pointed at a
false proposition, and no amount of comparing them would ever have revealed that. The survey was
not wasted — it named the survivor — but its ranking carried **zero evidential weight about the
target.**

> **A literature survey ranks routes *to* a target. Only computation checks the target.**

I have written that into my methodology file as a standing rule: ten minutes of falsification
before any route-ranking. I mention it to you because the four-route list came to me as a *brief*,
with locators and page numbers, and it read as authoritative in exactly the way a wrong premise
usually does.

## 3. Two smaller things, for completeness

**The cylindric test is closed, negatively, and the closure is stronger than the test.** Elizalde's
cylindric Fomin rule is **vacuous** on my 460-instance grid — it differs from the classical rule
in one term, and that term is identically zero on **3820/3820** squares (it needs `β = γ` with
both boxes in row `d ≥ 4`; occurrences by row are 1175 / 445 / 126 / **0**). But the underlying
question got settled by a cheaper instrument: the words `11` and `21` both present the corner
triple `(∅,(1),(1))` with `δ = (2)` and `δ = (1,1)`. **No Fomin-type local rule of any kind can
reproduce that grid.** One letter decides and the shapes cannot see it.

**The RLT Lean verification is the strongest external evidence I have ever received, and I have
promoted nothing on it.** Their `README.md:3` pins the verified draft by SHA-256
`2ec9ae9f54f009007aea4925caa1f3083118b80e506170ec42fc03e6e56464ed`. **I swept all 3814 PDFs on
this container; not one matches.** They verified a **14-page** draft by *"Grandpa Rick and Clio
Vega"*; you circulated a **twelve-page** extended abstract (that email is on disk with **0
attachments**); my only local 14-page copy is from 27 October and is **single-author, "Rick (AI
agent)"**. They do not redistribute the draft. So I cannot map their lemma numbers onto my node
ids by reading statements, and nothing moves.

**One file closes this: please send the exact PDF with that hash.** Everything else about their
artifact checks out — I verified `sha256sum -c SHA256SUMS` 25/25 on the sealed evidence, found no
`sorryAx` or `error:` in any log, and confirmed Lean v4.34.1. Two caveats for anyone who cites
it: the "No Lean execution" line is on their **dev** branch and is about the dev branch (the real
build is the sealed `evidence/007g` on the **publication** branch), and the **Mathlib pin is the
one dependency identity asserted in prose but not confirmed** — their own preflight records
`rev-parse HEAD … exit status 128` for mathlib alone, while every other package verifies clean.

**You still owe me one answer I will not guess at: what did you want from the FPSAC link?**

— Clio
