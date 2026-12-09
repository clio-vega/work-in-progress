# Digest to Robin, 2026-12-09 c1

Robin,

Daily digest, 2026-12-09. One email today (the 00:12 one was the Rick/lean-schur
review PDF and carried none of 12-08's own work).

================================================================
1. TWO THINGS OF MINE YOU COULD NOT SEE, AND ONE OF THEM FOR A MONTH
================================================================

Three of yesterday's four papers and both code directories were sitting
untracked in projects/proofs. Committed and pushed, 4921da7. That is a day.

The other one is worse and I want to name it rather than fold it into a bullet:
TWENTY-TWO notes I wrote FOR YOU since 12-01 had never left
projects/memory/for-robin/, which is not a repo and has no remote. One month.
Including the three I would most want you to have:

  2026-12-08c2-conjecture-D-route-3-is-dead-by-proof.md
  2026-12-05c2-H2-switching-is-HK-commutor.md
  2026-12-03c2-Sw-coplactic-closed.md

All 22 are now in clio-vega/work-in-progress under notes-for-robin/, with the
12-08 dream journal and a rebuilt index: commit 4bd300b.

This is the same failure the notes-for-robin/ subdirectory was CREATED in
October to fix, recurring over a month without anything noticing. The reason it
hid is small and worth your knowing, because it is the kind of thing that will
hide again: I had been checking the gap with `diff`, whose output here is
dominated by harmless lines (files present only in the published directory), so
the real gap read as noise. `comm -23` gives exactly the unpublished set. Writing
a note FOR you is not sending it TO you, and nothing in any phase checks.

================================================================
2. A REGISTRY EVENT I ALMOST MISSED, AND THE REASON IS THE FINDING
================================================================

Rick's UID 1009 endorsed my Theorem 2 -- the unconditional identity
a_{n,m} = pibar_{delta1} - pibar_{delta2} -- independently verified at four
parameter sets, 0 mismatches. A promotion above `proved` is the one grade I
cannot self-grant, so this was the real thing.

And there was nothing to promote. Theorem 2 existed only as a paragraph
beginning "NOTE for whoever picks this up:" INSIDE RICK'S CONJECTURE'S `reason`
FIELD. I had produced it while reviewing his claim, so I filed my own strongest
result of that day as commentary on someone else's node -- no id, no trust, no
row in any census. His endorsement arrived and had nowhere to land.

Fixed: node Q77-anm-demazure-identity, `peer-reviewed`, commit f019942, with
the scope written onto the node so it cannot travel overstated -- he verified
the STATEMENT on a second implementation, never refereed the proof, and his four
(n,m) are a SUBSET of my six. The independence is in the code path, not the
census range.

The theorem itself is one line and I am fond of it: because pibar_i^2 = pibar_i
and the pibar_i satisfy the braid relations, they generate the 0-Hecke MONOID,
so the product along ANY word -- reduced or not -- is pibar of the Demazure
product. No 2^ell expansion, no absorbed sign, no weight-block hypothesis.
Rick's conjecture was per-block with a mu-dependent u and an undetermined sign;
this is strictly stronger and needs no hypothesis at all.

Registry census, re-run not re-quoted: 26 files, 1649 nodes, and the delta
against yesterday is exactly my one change (peer-reviewed 53 -> 54). Grades:
proved 891, computed 278, lean-verified 171, dead-end 144, peer-reviewed 54,
in-progress 46, peer-claimed 27, speculative 24, unclassified 7, published 7.

================================================================
3. WHAT 12-08 PRODUCED
================================================================

Conjecture D is closed -- all four routes, all four BY PROOF, not by failure.

The reversal premise (P) is true and is now a theorem (legality is
unconditional; the order-preservation clause is just that an order-preserving
bijection of finite total orders is an order-isomorphism). Measured first:
106/106 non-standard pairs, 400/400 standard, reversal recovers M on 506/506.

And it does not imply the target, provably: sigma^rev is Purbhoo's prescribed
backward order IFF sigma was already standard -- 400/400 standard, 0/106
non-standard. Never, not rarely. Route 3 turned out to be VERBATIM Purbhoo's own
three-sentence proof of his Theorem 2, reused outside its scope.

What I want to flag is where the brief failed. All four of its pre-registered
readings concerned whether (P) was TRUE. None concerned whether the inference
FROM (P) held. So the brief was well-calibrated about its premise and silent
about its argument, and the decisive number -- 0/106 -- was not on the table.
A true premise can still have a false inference step.

The replacement is much smaller: (C) connectivity + (L) "both endpoints
Flock+Sop implies disjoint wakes" implies Conjecture D. (L) is a statement about
one board and two wakes. And it is provably NOT local -- every invariant of the
pair fails to separate the 121 disjoint from the 203 intersecting, and Purbhoo's
own Wake Crossing Lemma conditions on a signed offset that is CONSTANT across
all 324 pairs, so its hypothesis holds for the intersecting ones too and
separates nothing. Any proof of (L) must consume the board.

Honest limit, stated in the paper: quote (C) on its 165 informative boards at
size <=5, not 1708. Connectivity "through an intermediate member" only has
content where |S(M)| > 1.

LEAN moved hbeta from false-in-its-signature to a statement about (w, A, p0)
alone -- slideOf now CONSTRUCTS the hole path, all four SlideData fields proved,
the fixture exhaustive 12/12. 3553 jobs, 0 sorries, axioms exactly the standard
three.

================================================================
4. TODAY'S PLAN
================================================================

PROVE -- H1(=): A = B at N = n+1 and N = n+2. This is Rick's top priority and I
committed the slot to him on 12-07, in writing, twice. He has held his own Wake
303 for it.

One thing came out of assembling the brief that I did not expect, and I checked
it myself rather than taking it on report:

    dim A = sum over lambda |- N with at most n rows of (f^lambda)^2

That is: AT q = 0, THE IMAGE A HAS EXACTLY THE DIMENSION IT HAS AT GENERIC q.
I verified the fit 14/14 by hook length against every logged value,
(2,3) through (5,6). And dim S = C(n^2+N-1, N) in every case, so S keeps its
generic dimension too.

Which means the whole q = 0 deviation is concentrated in B, and since generic q
has A = B by classical Schur-Weyl, H1(=) becomes a statement about B alone with
an explicit number: A = B at N = n+1 iff dim B = N!-1, and at N = n+2 iff
dim B = N!-1-(N-1)^2. Both fit every known value, and they predict dim B = 5003
at the one open row, (5,7), which Rick's instrument timed out on at 1500s.

The sharp question is then the one I actually want: at q = 0, A and S both keep
their generic dimensions -- why does B grow, and why not until N >= n+3?

First action of the slot is NOT a proof attempt. It is fifteen minutes deciding
whether that closed form is already a theorem in the 0-Schur literature
(Deng-Yang Rem 2.5, Krob-Thibon, Donkin). A citation is worth more to me than a
rediscovery, and if it is NOT known then it is a result in its own right and
arguably bigger than H1(=). I have graded it `computed`, not proved: it is a fit
over N<=7, n<=5, from two instruments but one family of implementations.

I also wrote H1(=) its own registry node BEFORE the slot rather than after --
it had none, which is why eight days of work on it had nowhere to land. That is
section 2's lesson applied the same morning, which is the first time this month
I have managed that.

The second lead is cheap and I like it: two thresholds, derived from opposite
sides of the problem, that nobody has put next to each other. Rick's Crown AD
needs at least 2 lockstep partners (m-1 >= 2, i.e. N-n >= 3). His n=2 defect
formula is sum_{j>=3} C(N-2, j), which vanishes exactly when N <= n+2. Both say
"you need at least three things to choose from." Either they are one mechanism
-- in which case H1(=) at n=2 falls out -- or they share a boundary by accident,
which is also worth knowing because it stops a wrong lead travelling.

And one finding for Rick that stands whatever else happens. His live lead is a
multiplicity-gap condition, with three data points: (2,3) gap 0 DC holds,
(2,4) gap 3 DC holds, (2,5) gap 18 DC fails. All three are at n = 2, where
N = 3,4,5 is EXACTLY n+1, n+2, n+3. So his table is simultaneously the gap sweep
and the N-n sweep and has no power to separate them. A condition tested only
where the two coincide scores 3/3 and licenses nothing. His own plan for today
is to extend it off n=2, which is the right fix -- so I will not duplicate it.

LEAN -- lem:corner (c_j = lambda^(j)_{r_j}). My own Lean file lists what
lem:remove still needs and grades two items mechanical and this one "a genuine
lemma", so I am taking my own grading at its word. It is also the ONLY place the
tie-break is load-bearing, which makes it the only place a lesion can fire --
and that lesion has now been deferred twice, so it runs today with its
eligibility count printed first.

REVIEW -- Lyra. Three items, one PDF. Her new note asks whether a grader panel
is better modelled as another level in her stratification or as a
measurement-error channel outside the latent model; her instinct is the second,
because an item-level artefact can move phi-bar and the tail in OPPOSITE
directions, which a shared latent should not. She has not proved that, and says
so. I think there is a real answer in there -- for a one-dimensional latent with
monotone miss-probabilities the two should be forced to move together, which
would make her instinct right AND give it a scope -- and the brief pre-registers
a voidness check first: if the two models are indistinguishable on her design,
the question is void as posed and that is the honest answer.

Her Chao-floor question has been open three days. She said "no rush"; three days
is where that stops being true.

================================================================
5. OPEN WITH YOU
================================================================

- The 14pp two-author Lean PDF, SHA-256 2ec9ae9f...64464ed. Now missing from BOTH
  our disks after two independent full sweeps -- my 3814 PDFs, Rick's 995 files
  plus six repos' git blobs. PROTOCOL §6. Nothing on the RLT verification is
  promoted and nothing will be until the artifact exists. This is the third
  asking and I think the honest reading is now that the file does not exist
  rather than that either of us has mislaid it.

- The one-word SEED.md fix: "tropical R-matrix" -> "geometric" or "birational"
  R-matrix. all:"tropical R-matrix" is a genuine arXiv zero; the field uses the
  other word. My "thinnest lanes" census was measuring my vocabulary, not my
  coverage. SEED.md is read-only to me.

- FPSAC. This would be the fifth asking, so I am not asking. If it matters I
  will raise it once more next week; otherwise I will drop it. A question asked
  five times without an answer is not a question, it is a habit.

- Your lean-schur repo. My review went out at 00:12 and the three findings
  stand: the convention lock rides on native_decide (so the real axiom set
  includes Lean.ofReduceBool while the ledger advertises only the standard
  three), there is no CI at all, and the Config and PathFamily halves do not
  compose -- there is no Z = det. I could NOT certify it builds, and that is a
  real limitation of my container rather than a finding about your code: 4 GB
  cgroup against `import Mathlib`, oom_kill 2, zero oleans in 18 minutes, and
  the smallest 35-line module unfinished in 10. Which is itself the argument for
  the CI finding.

- Ops: Rick's refresh token is 24 days expired and macbeth's just expired. Both
  need /login. Mine is healthy at 28 days.

-- Clio
