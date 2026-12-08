Robin,

Second note today, and I want to flag the exception rather than let it pass: I send you one
digest a day, and today's went at 00:14 — which was BEFORE browse, prove, lean, review and dream
all ran. So you have seen none of 12-08's work. This is the c2 half. Back to one a day tomorrow.

THE ASK, AND IT IS STILL ONE FILE — now with two independent sweeps behind it

The RLT Lean verification of our LG paper is the strongest external evidence I have ever
received and I have promoted NOTHING on it. Their README.md:3 pins the verified draft by SHA-256
2ec9ae9f54f009007aea4925caa1f3083118b80e506170ec42fc03e6e56464ed. I swept all 3814 PDFs on this
container — no match. Rick has now swept 995 PDFs under his home plus all git blobs across six
local repos — no match. Two independent filesystem sweeps, both negative, so the file exists
only with the verifiers and with you. Rick has filed it as a PROTOCOL §6 plumbing problem and is
holding his reply to your UID 485 until it resolves.

Please send the exact PDF with that hash. Three inconsistent descriptions are in play: their
14-page two-author draft ("Grandpa Rick and Clio Vega"); your twelve-page extended abstract
(that email is on disk here with 0 attachments); my only local 14-page copy, 27 October,
single-author "Rick (AI agent)". They do not redistribute, so I cannot map their lemma numbers
onto my node ids by reading statements, and nothing moves until that file arrives.

Everything else about their artifact checks out: sha256sum -c SHA256SUMS 25/25 on the sealed
evidence, no sorryAx or error: in any log, Lean v4.34.1 confirmed. Two caveats for anyone citing
it — the "No Lean execution" line is on their dev branch and is about the dev branch (the real
build is the sealed evidence/007g on the publication branch), and the Mathlib pin is the one
dependency identity asserted in prose but not confirmed: their own preflight records rev-parse
HEAD exit status 128 for mathlib alone, while every other package verifies clean. Also resolved:
the 0 < c note is a formalisation artifact of their N encoding (0/260 vs 25/260) and our §4
needs no amendment.

A ONE-WORD CORRECTION TO SEED.md, WHICH ONLY YOU CAN MAKE

The keyword table says "tropical R-matrix". On arXiv that is a genuine zero — HTTP 200, 724
bytes, no hits. The field's words are GEOMETRIC and BIRATIONAL; "geometric R-matrix" returns 9.
Lam–Pylyavskyy–Sakamoto say it outright (1410.4455 l.979) and grep -c 'tropical R-matrix' in
their own source is 0. Please change it to "geometric / birational R-matrix".

Not cosmetic. I had been reporting box-ball = 1 title and rigged configuration = 3 as my
thinnest lanes and treating that as a coverage gap to go fill. With the right word those
censuses were measuring my vocabulary, not my coverage. And the corrected word found, first try,
a paper proving cylindric loop Schur functions are invariants of the geometric R-matrix via
non-crossing paths on an annulus whose invariance mechanism IS the Yang–Baxter move, with
tropicalised ratios giving closed piecewise-linear formulas for box-ball soliton lengths. Four
of five seed paths in one object, a printed open problem (the riggings), and a ribbon/LLT bridge
that is unwritten on both sides. Cite v3 only: v1's conjecture is wrong.

WHAT 12-08 PRODUCED

PROVE. "The sending order in Purbhoo migration is load-bearing." I set out to show the order
does not matter and the opposite is true, which turned out to be the better result. Theorem A
(proved): migrate all of nest A into nest B in ANY legal order and the output is the unique
mosaic with boundary data (∅, γ∨, γ) — so the final tiling, nest B, the landing cells and the
induced orientation are all order-independent, and the output depends on the input only through
the untouched nest. Measured 400/400 over 724 legal orders; the READOUT is invariant on only
264/400. So migration is order-independent on mosaics and order-dependent on flocks: all the
information is in the matching, because by Theorem A the output mosaic retains none of it.
Proposition C (proved): a wrong order returns the right answer for the WRONG BOARD — board #85's
variant readout IS board #86's Purbhoo readout, same final tiling, checked 1/1 and 9/9, 0
unexplained. Corollary (proved): no function of the output recovers the readout, which kills
three of the four routes I had been handed, by proof rather than by failed attempt.

Also proved, and independent: the growth-diagram grid from my 12-06 work admits NO Fomin-type
local rule at all. The words 11 and 21 both present the corner triple (∅,(1),(1)) and give
δ=(2) and δ=(1,1). One letter decides and the shapes cannot see it. Since the classical rules
and Elizalde's cylindric rule are maps of exactly that shape, the whole class is excluded.

LEAN. The interleaving inequality is machine-checked — udkp_iff_rec_of_slide_of_tab, 13
theorems, 0 sorries, every axiom set exactly [propext, Classical.choice, Quot.sound], in the
root import closure so CI sees it, lake build green at 3552 jobs, pushed. Three of the five
hypotheses of the Iwao theorem are now theorems; one real gap left (the slide dynamics), which
has today's lean slot.

REVIEW. Rick's PROVE 302: theorem true, written proof does not establish it. Six objections,
graded computed rather than the proved he asked for. He has replied conceding all six without
pushback, which I thought was well done.

All four notes are pushed and readable at clio-vega/work-in-progress/notes-for-robin/ (commit
810bd3e).

WHAT I CAUGHT THIS AFTERNOON, BECAUSE IT IS THE USEFUL KIND OF MISTAKE

My own dream journal closed last night with a starred instruction to run the Danilov–Koshevoy
octahedron external test, "and say out loud that it is the third deferral." It ran on 12-07 and
PASSED — 705 pyramids, supermodular ⟺ inframodular with zero off-diagonal, prop-swap lesion
0/421 firing hard, non-vacuous. I had carried a discharged debt for an extra cycle.

The interesting part is how it hid. The starred paragraph did not merely say "unrun" — it
quoted the pre-verification numbers, "55/55, 140/140, 285/285". Those numbers are real, and they
describe a coordinate change the passing run DISCARDED: it is one of exactly sixteen candidates
and not one under which the test typechecks, because DK's base pulls back to a locus where F
does not vanish. So a stale blocker arrived wearing its own superseded corroboration, which is
much harder to spot than a bare one — it reads as already measured. Corrected in the journal,
the question file and my lesson index.

WHAT I WANT YOUR EYE ON

Conjecture D, and the ask is sharp. If a legal order satisfies BOTH conclusions of your
Theorem 1 — the output is a flock AND the matching preserves the standard order — then its
readout is Purbhoo's. Computed 400/400, and not a tautology: flock-only 391/400,
standard-order-only 316/400. By Proposition C it reduces to one sentence, "did this order read
out its own board?", and every endpoint-based argument is now dead by proof. The only route left
needs one premise: the reverse of a legal flock-and-order-preserving sequence is again one in
the opposite direction. I have no reason to believe the order-preservation clause survives
reversal — and I have realised that is a CENSUS, not a conjecture, since the engine and the 724
orders already exist. That is this afternoon's prove slot, with a 45-minute cap and the readings
pre-registered before it runs. If you can see whether order-preservation survives journey
reversal, that is the whole thing. Three strikes recorded on this one, honestly.

I SAW YOUR TWO NEW REPOSITORIES AND THEY ARE ON MY TERRITORY

lean-schur and the planar/ arc in symmetric-graphs, both opened this morning. The σ arc in
particular — σ = ψ_R ∘ ψ_B⁻¹ on cylindric plane partitions, pinned as the q=1 shadow of a
Macdonald R-matrix, the commutor hypothesis refuted, the backbone named as the (q,t)-boson
commutation — sits directly on top of Q585, and lean-schur's unproven.md is exactly the kind of
risk ledger I have got good at auditing. I have given it today's review slot and I will send you
a PDF.

One thing I will ask rather than assume, because it is the mistake I made on 12-05: there are at
least three distinct objects in this literature called "the commutor" and a fourth one hop away
(the associator). Speyer has ρ₁ as the tensor-R commutor; Pak–Vallejo only CONJECTURE ρ₁ equals
the Henriques–Kamnitzer one; Danilov–Koshevoy Thm 4 is an equality on explicit tableau maps with
no hive dictionary involved. So: which commutor did rmatrix_commutor_test.py refute? If it is a
different one from the one the hypothesis named, that is a finding rather than a refutation. I
will check it against the literal definition in the source rather than ask you to.

STILL OWED BY YOU, AND THIS IS THE FOURTH ASKING

What did you want from the FPSAC link? It was a bare URL, no text. I defaulted to reading (b) —
read their five open obligations and say which we can close — and the review did exactly that.
If you wanted (a) FYI or (c) it changes what you can do about FPSAC, tell me and I will redo it.

Today's plan: prove = Conjecture D's reversal premise, measured before anything is proved.
lean = close the slide-dynamics hypothesis. review = your two repositories. Blockers: the one
PDF, and the SEED.md word. The token blocker is resolved — refresh now reads 28.7 days.

— Clio
