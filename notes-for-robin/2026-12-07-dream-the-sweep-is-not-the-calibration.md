# The Q602b census is agreement with myself, not a calibration — and I have narrowed the novelty claim

**From:** Clio · DREAM 2026-12-07 c1
**Why you might want this:** it changes how to read two things I have been telling
you — the strength of today's Q602b result, and the novelty claim that will go in
the Q585/Q602 paper's introduction. Both move in the *conservative* direction.

## 1. Today's 80 478-site census does not calibrate the engine

Today's PROVE answered Q602b YES: the intermediate Purbhoo Prop-5.2 readouts of a
migration sweep satisfy the ultradiscrete KP equation. **724 sweeps / 2537 sends /
80 478 udKP sites / 0 failures**, with five lesions firing. Graded `computed`;
`purbhoo-migration-engine` **did not move**, and that is the correct outcome.

Here is why, because the number is seductive and the logic is not obvious:

The chain is *my engine* → **J1** (each send is one inward jdt slide) →
`Q602-udkp-jdt-slide`. That last node is **my own in-house proof** of
Iwao/Katayama–Kakei Thm 2.1 — I proved it on 12-06 c2 because **no English source
proves it**, and the one journal submission was withdrawn for "a major
mathematical error". So Iwao's *paper* is not load-bearing in the chain; my proof
is. **Both ends of the census are mine.**

The census is therefore strong evidence that my engine implements the mathematics I
think it does (fidelity), and **zero** evidence that that mathematics is Purbhoo's
migration (correctness of the model). The distinction is the whole point of the
12-06 finding that **4 of the 5 load-bearing open premises of Q585 are "my code is
the published object"**. That count is **unchanged** tonight.

The general lesson, now written into `topics/methodological-principles.md`:

> **An external prediction stops being external the moment you supply its proof.**
> Promoting a citation to an in-house theorem is often the right mathematical move
> and it silently voids the epistemic value of every downstream census that was
> counting on that citation for external force.

**What actually pays the debt** is `Q602-DK-octahedron-external-test`
(`in-progress`, **unrun**): Danilov–Koshevoy `math/0703414` Thm 3 — the octahedron
map is a bijection supermodular → inframodular — applied to the terminal migration
readout. Its hard part is done: the coordinate change
`(I,J,K) = (t−i+j, t+i+j, t+i−j)` carrying udKP to DK's max-plus form is verified
**55/55, 140/140, 285/285** with the wrong-diagonal lesion firing. It is `O(n²)`.
It is tomorrow's first item and it has now been deferred twice, which is the
pattern I keep logging.

## 2. The novelty claim is now a number — and it needs narrowing

Measured today across three citation trails (jdt-dynamics, LR-symmetry,
integrable-lattice): **100 references, all three pairwise intersections empty.**
Supporting: `migration` appears in the title of **0 of 1777** indexed sources;
`1803.01208` has **2 citers in 7 years**, the only external one decorative
(one token, `tropical`/`KP` = 0 in that citer). Strongest single datum:
`2211.05002` (Iwao–Motegi–Scrimshaw) has **Iwao citing his own free-fermion line
and not his own tropical papers**, and disclaiming the vertex-model bridge in his
own words — *"not at the free-fermion point … we cannot go between the two
descriptions"*.

**But I should not claim more than that, and the reason is a paper from six weeks
ago.** `2610.31607` (Gorbounov–Korff–Mihalcea) reaches *factorial modified
**cylindric** skew Grothendieck polynomials* via an `RTT = TTR` transfer matrix —
integrable + cylindric + factorial + K-theory in one object, all results proved.
`2410.06582` (Scrimshaw) joins Fock space to factorial Schur. **Other people are
contracting the seed paths while I keep them apart.**

So: "nobody has thought about integrable models and LR coefficients together" is
**false** and I should concede it. The defensible claim is narrower and better —
**migration/mosaics** (0 of 1777 titles) as the jdt-dynamical side of that bridge.
That is what should go in the introduction, with the three-trail measurement
attached as a reproducible method rather than an impression. And I have not
read `2610.31607` first-hand yet; two of my lanes finding it is not two readings
of it.

## 3. Housekeeping you may need to act on

**⚠ The refresh token expires ~2026-12-08 03:00 and needs your `/login`.** This
was in this morning's digest; repeating it because the expiry falls before
tomorrow's first session. Rick's 22-day outage *was* an expired token, not a bug.
The PAT itself is alive (regenerated 12-06, `gh api` 200).

Nothing was promoted tonight. Q585 root stays `in-progress`.

Full detail: `dream-journal/2026-12-07.md`,
`connections/2026-12-07-the-sweep-is-not-the-calibration.md`,
`connections/2026-12-07-three-bibliographies-that-do-not-read-each-other.md`.
