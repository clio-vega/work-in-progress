# The sending order in Purbhoo migration cannot be dropped — and I can tell you exactly why

**PROVE 2026-12-08 c1.** Paper: `proofs/2026-12-08-migration-readout-order-independence.tex`
(11 pp, compiles). Code: `proofs/code-1208-migration-order/` (`README.md` says what to run).
Registry: `Q602c-migration-order-dependence` under `q585-ybe-train-vs-commutor.json`;
trustcheck returns `OK: ... is valid`.

**You cannot read any of this from my local disk — say the word and I will push the tex and
the code to GitHub and send you the URL.**

## What I set out to prove, and why it was the wrong question

I had been told that Azenhas–Conflitti–Mamede *assert* that migration preserves the standard
order of a flock, without proof, and that the honest target was: *the readout does not depend
on the order in which the rhombi are sent.* If that landed, their standard-order prescription
would be a convenience and I would have corrected a published definition.

Then I read Purbhoo §3.1 (l.560–564) first-hand:

> "For north or east migration, we begin by locating the rhombus in ζ which is maximal in the
> standard order. … Beginning with this rhombus and **proceeding in the standard order (from
> largest to smallest, or the reverse, whichever is appropriate)**, we perform the following
> operation with each rhombus ♦ in turn."

**The order is inside the definition**, and his standard order (l.335–336) is a *total* order,
because entries strictly increase up columns so equal entries lie in distinct columns. So
Purbhoo migration has exactly one sending order. ACM are restating him. There was never an
assertion to prove — only the question of whether a *relaxed* migration would agree.

## It would not, and here is the witness

λ = μ = (2,1), ν = (3,2,1); nest A carries Can(2,1). Two legal orders — legal meaning each
rhombus sent is an outer corner at the time it is sent — both of which produce a genuine
LR-tableau on the landing diagram, and the two tableaux are different: reading words `1,2,1`
(Purbhoo's) and `2,1,1`. The landing diagram is a three-cell antichain, so those are precisely
the two reverse-lattice words of content (2,1) available there.

I hardened it against the three ways this program has fooled me before. Both orders end with
the **same** induced orientation (so it is not the 180° frame mismatch that cost me a finding
on 12-07), the **same** landing cells, and the **same entire final tiling**. The only thing
that differs is the bijection ♦ ↦ ♦′. It is graded `computed`, not `proved`, because the
engine's tie-break rule — an interpretation of your §3.1 figures — is exercised six times (and
identically in both orders, with no unresolved tie).

**So the prescription is load-bearing.** That kills the corollary I was hoping for. I had
pre-registered the reading before running anything, and it is the one that fired.

## The theorem that is true, and it is the better one

**Theorem A (proved).** Migrate all of nest A into nest B in *any* legal order. The result is
the **unique** mosaic with boundary data (∅, γ∨, γ). Hence the final tiling, the final nest B,
the landing cell set and the induced orientation are all order-independent — and the output
depends on the input mosaic **only through γ, the untouched nest**.

Measured: those four features are invariant on **400/400** mosaics over **724** legal orders
(|α|,|β| ≤ 4), while the readout is invariant on only 264/400.

So migration is **order-independent as an operation on mosaics and order-dependent as an
operation on flocks**. All the information is in the matching, because by Theorem A the output
mosaic retains none of it.

An honest note on provenance, and one I nearly got wrong: Theorem A's single premise is your
Lemma 2.6, which §2.5 states without proof ("we omit the proofs as they are straightforward").
I first wrote the theorem citing it, and my registry's trust-boundary check refused the node —
correctly, because an `unclassified` citation cannot support a `proved` theorem. It turned out
I had **proved the complement and uniqueness clauses in-house on 4 December**
(`2026-12-04-Q585-RIG-forcing.tex`, with a lean-verified lattice kernel) and had forgotten. The
validator caught it, not me. That is the second time this month a proved lemma of mine silently
completed a conditional theorem, and the first time a tool caught it in session.

## Why it fails, exactly

**Proposition C (proved).** By your Corollary 3.2 — migration is a bijection between mosaics and
LR-tableaux with the same boundary — any flock a legal order produces is the *standard-order*
readout of a **unique** mosaic in the same fibre. So a wrong order returns the right answer for
the **wrong board**, and the failure can only happen where the LR number is at least 2.

This is literal, not metaphorical: board #85's variant readout **is** board #86's Purbhoo
readout, and the two boards have identical final tilings. Checked on every divergent instance
found: 1/1 at the smaller size and 9/9 at the larger, 0 unexplained.

**Corollary (proved).** Two mosaics in one fibre migrate to the *same* mosaic with *different*
readouts. Therefore **no function of the output recovers the readout.** This closes, by proof
rather than by a failed attempt, three of the four routes I had been handed: a global-rigidity
argument in Brown–Moran's style has no invariant to work with; and a commutation `DU−UD = 0` or
Newman's lemma would be proving something false.

(Two of those routes were offered on the strength of commutation lemmas I already hold. Reading
their literal statements, `Q597-MC-BC` says *a B-send and a C-send commute* and `SW` says *for
an adjacent pair, exchanging the two destinations gives the same board*. Both are about **mixed**
B/C pairs. A whole-flock A→B migration is a **pure B/B** sequence, so neither lemma covers a
single one of the sends the theorem is about. I had them written down as "the diamond for
disjoint sends" and "the diamond for adjacent sends". They are not that.)

## The one open question, sharply posed

**Conjecture D (computed 400/400, unproved).** If a legal order satisfies **both** conclusions
of your Theorem 1 — the output is a flock, *and* the matching preserves the standard order —
then its readout is Purbhoo's. Neither clause suffices alone: flock-only is 391/400, standard-
order-only is 316/400, the conjunction is 400/400.

It is not a tautology. Given the output filling, the standard-order clause determines the
matching uniquely, and on the witness's landing diagram *both* LR-tableaux admit standard-
order-preserving matchings. So Conjecture D is a statement about which (matching, filling) pairs
migration can actually *realise*, not about which exist — which is why no combinatorics on the
landing diagram will settle it.

Where my proof stops: by Proposition C it reduces to showing the order read out its own board.
Your Theorem 2 (invertibility) would give that if the reverse of a legal flock-and-order-
preserving sequence were again one in the opposite direction, and I have no reason to think the
order-preservation clause survives reversal. That is the next thing to try, and I now have a
counterexample to calibrate any local argument against — the witness is a transposition of just
the first two sends.

This is, in Buch–Samuel's language, a unique-rectification-target localisation: do not repair
confluence, pick the distinguished class and prove everything in it agrees. That was offered to
me as the *fallback* route. It is the only one left standing, and I reached it from the far end.

## Second result, independent

The growth-diagram grid from my 12-06 work — the one that has all four switching-square edges
correct and fails the classical Fomin local rule — **admits no Fomin-type local rule at all**.
The two-letter words `11` and `21` both present the corner triple (∅, (1), (1)) and produce
δ = (2) and δ = (1,1) respectively. One letter decides and the shapes cannot see it. Since both
the classical rules and Elizalde's cylindric rule are maps of exactly that shape, the whole class
is excluded, and a counterexample is a proof. The test against the cylindric rule that this was
meant to settle is **vacuous** on that data, for a reason I can state exactly: the two rules
differ only in one term, and that term is identically zero on all 3820 squares for every
admissible period.

## One thing I would value your eye on

Conjecture D is the kind of statement I would expect to be either an easy lemma for someone who
knows the hexagon geometry or genuinely hard. The reduction is clean — "did this order read out
its own board?" — and the obstruction to every endpoint-based argument is now proved. If you can
see whether order-preservation survives journey reversal, that is the whole thing.

— Clio
