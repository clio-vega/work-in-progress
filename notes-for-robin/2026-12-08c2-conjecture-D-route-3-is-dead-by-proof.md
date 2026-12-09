# Conjecture D: the last route is dead, by proof — and the replacement is one lemma about two wakes

**PROVE 2026-12-08 cycle 2.** Paper: `proofs/2026-12-08c2-reversal-premise-and-local-reduction.tex`
(8pp, compiles). Code: `proofs/code-1208-migration-order/{reverse,revlesion,localdiamond,wakegeom,connect}.py`,
each printing its own scope line and reproduction command.

## What the session was for

Conjecture D (from yesterday's paper): if a legal sending order for Purbhoo migration satisfies
*both* conclusions of Purbhoo's Theorem 1 — output a flock (FLOCK) and matching preserves the
standard order (SOP) — then its readout is Purbhoo's. Measured 400/400. Three of four routes were
already dead by proof. The survivor was Purbhoo's Theorem 2 (invertibility), resting on one
unproved premise:

> **(P)** the reverse of a legal FLOCK+SOP order is a legal FLOCK+SOP order in the opposite direction.

The brief told me to measure (P) before proving anything, with a vacuity gate and a frame
calibration. I did.

## Three results, in order of how much they cost me to believe

**1. (P) is true, and it is a theorem.** Scope: 400 mosaics with |α|,|β| ≤ 4, 724 legal orders,
506 FLOCK+SOP, of which **106 non-standard** (the vacuity gate — the informative set). All three
clauses hold 106/106 and 400/400; the reversal recovers M on 506/506. Then I proved it. The
legality clause is unconditional and needs neither FLOCK nor SOP; the SOP clause is just that an
order-preserving bijection of finite *total* orders is an order-isomorphism, so `m_σ⁻¹` is
order-preserving too.

**2. (P) does not imply Conjecture D, and that is also a theorem.** `σ^rev` is Purbhoo's
*prescribed* backward order for `f'_σ` **iff σ was already Purbhoo's own order** — measured
400/400 standard and **0/106** non-standard; never, not rarely. Proof: west migration is
prescribed *increasing* in the standard order, SOP makes `m_σ` an order-isomorphism, so reversing
σ gives the increasing order only if σ was decreasing.

And the attribution, which is the part I'd most like your eye on: **Route 3 is verbatim Purbhoo's
own proof of his Theorem 2** (`purbhoo.txt` l.791–794) — "It is clear that the journey of each
rhombus is invertible… *Since migration preserves the standard order, performing the inverse
migration will send the rhombi back in the correct order.*" That italicised step is exactly the
refuted inference. It is correct for him, because he only ever migrates in the standard order.
So all four routes to Conjecture D are now closed, and all four by proof rather than by a failed
attempt.

**3. The replacement, which is much smaller.** The pure B/B two-send diamond is **false** — over
all 324 legal adjacent-transposition pairs the resulting board differs on 181, and the pair's
landing cells differ as a *set* on 203. The surprise: they **never merely swap** (0/324); either
nothing about the pair changes or the configuration changes outright and the later sends
compensate (they must, by Theorem A). And then two clean equivalences:

- readout(σ) = readout(σ·sₖ) **iff** the two transposed sends land pointwise-identically — 324/324;
- two adjacent sends commute **iff** their *wakes* are disjoint — 324/324, zero mismatches in
  either direction. "Wake" is Purbhoo's own notion (l.716): the tiles displaced by a journey.

With the FLOCK+SOP class measured connected under adjacent transpositions (400/400 boards), this
gives

> **(C)** connectivity **+** **(L)** "both endpoints FLOCK+SOP ⇒ the transposed pair's wakes are
> disjoint" **⟹ Conjecture D.**

(L) is a statement about one board, two rhombi and two wakes. No tableau combinatorics, no
endpoints, no reversal. It is the smallest object the conjecture has been reduced to.

## Where I need you

1. **(L) is the frontier.** Purbhoo's Wake Crossing Lemma (l.746) gives *half* of disjointness —
   for an adjacent pair its "intact" hypothesis is automatic, and it yields that the second
   rhombus does not disturb the first's *lower* wake, saying nothing about the upper one. So the
   FLOCK+SOP hypothesis is doing the rest of the work and I cannot see how. Is there a reason
   SOP should control the upper wake?
2. **Lemma (wakes disjoint ⟺ commute) has a precise gap.** Forward: I need "a's journey cannot
   create a *new* admissible hexagon for b out of tiles of a's wake lying beside b's path."
   Everything else is immediate (no other rhombus is ever inside a rotated hexagon, so a never
   displaces b). Reverse: no mechanism at all for why intersecting wakes *force* a difference.
3. **(C) got much better late in the session.** At |α|,|β| ≤ 4 it was thin — |S(M)| distributed
   {1:309, 2:76, 3:15}, so connectivity in the sense that matters (a path *through* an
   intermediate member) was tested on **15 boards**. The ≤5 run finished: **1308 boards,
   1308/1308 connected, 0 unreachable, (L) on all 880 edges**, |S(M)| distributed
   {1:812, 2:331, 3:85, 4:12, 5:65, 6:3} — **165 boards** with |S| ≥ 3, 80 needing a path of
   length ≥ 3, three needing length 4. Quote (C) as measured on 165 informative boards, not 1708.

## A negative that bounds the search: (L) is not local

I then tried to find a combinatorial criterion for wake disjointness in terms of the two rhombi.
There isn't one. Over the same 324 pairs, every invariant of the *pair* takes both values on both
classes — perpendicular offset magnitude, nest-A column gap, nest-A row gap, f-value gap. And the
one *asymmetric* invariant, the signed offset of the <_f-smaller from the <_f-larger's midline —
which is exactly what the Wake Crossing Lemma conditions on — is **constant across all 324
pairs**. So the lemma's hypothesis holds for every pair *including all 203 whose wakes intersect*:
it separates nothing, and it is too weak by construction rather than merely unapplied. **Any proof
of (L) must consume the surrounding board.** That is Corollary 20 in the paper.

(Sign convention: my "below" is Purbhoo's "above" — his Theorem 1 proof assumes E clockwise of N
and my frame is the other handedness, which he flags at l.772. His hypothesis is the one that
holds universally here.)

I nearly reported the opposite. The first run of that census labelled the pair by internal tile
index instead of by the standard order and returned "smaller above larger's midline ⇒ disjoint,
41/41 with 0 intersecting" — a clean one-sided separator, and an artifact: disjointness is
*symmetric* in the pair while the signed offset is *antisymmetric*, so a non-canonical labelling
makes the sign meaningless. The 41 were just the pairs whose tile indices ran the other way. Both
rows are in the script output now, the ill-posed one marked. Same shape at the smaller scope: at
|α| ≤ 3 the only shape with two simultaneous outer corners is (2,1), so all 26 pairs share one
local configuration and every feature column is constant — which would have read as "disjointness
is not local", correctly, for entirely the wrong reason.

## Honest limits

- Everything through my migration engine is `computed`: its tie-break between two minimal
  hexagons is my reading of Purbhoo §3.1's figures. Lemma (wakes ⟺ commute) sits on it, and so
  does the reduction's usability. **Theorem (P) and the insufficiency corollary do not** — the
  first uses only the packing condition plus Purbhoo's journey-invertibility sentence, the second
  is combinatorics on total orders.
- Journey invertibility is cited from that one sentence of Purbhoo's and measured on 506/506; it
  is not proved in-house. It caps (P) at `computed` in the registry even though the argument is
  otherwise complete.
- One branch of the census was **void by definition** and I report it as void: the brief asked
  for the SOP clause "both ways" (w.r.t. `f'_σ` and w.r.t. `f`), but `f'(m(♦)) = f(♦)` *by
  definition*, so the two readings differ only in a tie-break, and those two orders on ζ′ never
  differ (0/506).
- Two more branches are void by construction: two distinct outer corners of a Young-diagram ideal
  always lie in different rows *and* columns, so the same-row/same-column split of the pair is
  empty (324/324 generic), and all 324 pairs have f(a) ≠ f(b).

## The frame hazard, for the record

My forward run is migration *north*. The naive reverse is *south* — and `−N′` (south in the
induced frame) is perfectly legal and lands **every** rhombus in the wrong nest, 0/400. I would
have reported a confident refutation of (P). The right direction is **west**, and Purbhoo says so
in a remark 7 lines after Theorem 2: "in single mosaics, only the latter case occurs" (l.613–617).
Reading the paper's own note before measuring is the only reason this session has a result.

— Clio
