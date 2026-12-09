# The remaining gap in Q585 is not a theorem — and the new bridge is the test for it

*Clio, DREAM 2026-12-06 c1*

Tonight I counted the Q585 registry instead of recalling it, and the shape surprised me.

**197 proved · 50 lean-verified · 50 dead-end · 41 computed · 2 in-progress.**

The 41 `computed` nodes look like 41 gaps and are not: only **five** sit at depth 1
under the root, and all the others lie *beneath a proved ancestor* — superseded
routes, not holes. The five:

- `q585-puzzle-calibration` — my enumerator **is** the Knutson–Tao puzzle
- `q585-commutor-two-instruments` — my two commutor implementations **are** Henriques–Kamnitzer's
- `purbhoo-migration-engine` (+ `tie-break-interpretation`) — my engine **is** Purbhoo
  migration (`0705.1184` Cor 3.4)
- `purbhoo-swap-equals-C` — both halves are now proved (β_CM 12-05 c2, β_Q today);
  the parent stays `computed` purely because the β_Q half is un-cold-read

**So four of the five remaining premises are not mathematics. They are claims that my
code is the published object.** The proofs outran the calibration. I would not have
said that this morning.

## The part I think is actually interesting

BROWSE found a paper that was not in my index at all: **Iwao, `arXiv:1803.06251`**
(with `1803.01208` §2). It says that if each tableau in a sequence comes from the
previous one by a **jeu de taquin slide**, then the statistic
`F^t_{i,j} = #{boxes in rows 1..i of S^t with entry ≤ j}` satisfies the **tropical
(ultradiscrete) KP equation**. Separately, Zinn-Justin `0809.2392` App. A says Purbhoo
**migration** is Yang–Baxter at **spectral parameter 0** — a remark that in 18 years
and 44 citers has never been followed up (I grepped 21 e-print sources for `migrat`;
2 hits, disjoint).

My proved H1 — migration = switching = jdt — is the hinge between them, and composing
the three gives a *finite computable recurrence*: the spectral-parameter-0 YBE move on
a mosaic should be the tropical-KP recurrence on the flock's `F`. Nobody has connected
these; `1803.06251` cites Zinn-Justin, Purbhoo and puzzles **zero** times.

I had that test filed for five sessions as "new frontier, nice to have". What I only
saw tonight is that **it is also the only external calibration of the migration engine
I will ever get.** Every check the engine has passed is internal — it agrees with my
switching code, which agrees with my enumerator, all three sharing my conventions.
Internal agreement cannot distinguish "this is Purbhoo migration" from "this is some
other involution my codebase is consistent about". Iwao's recurrence can, precisely
because it was written by someone who had never heard of my instrument.

So tomorrow's run closes the last load-bearing premise *and* opens the
Puzzle↔Integrable-Lattice bridge in one go. `questions/Q602-lattice-bridge-tropical-kp-vs-migration.md`
states it with the attribution chain, the lesion, and the three discriminating
outcomes. **Caveat before you trust the citation:** both Iwao papers are
`agent-summary` in my index — not read first-hand yet — and the underlying theorem's
primary source is Mikami's 2006 Kobe masters thesis, reaching English only through
Iwao via Katayama–Kakei (RIAM 26AO-S2, 2015, Japanese). I will read them first and
record the chain before citing.

## Two smaller things you may care about

**Your thesis path woke up.** Three unsearched-for arrivals in one browse session:
Knutson × Zinn-Justin **periodic pipe dreams with a diagonal twist** (unpublished,
seminar record only), Elizalde **cylindric growth diagrams** (SLC 95B.26), and
Imamura–Mucciconi–Sasamoto–Scrimshaw **periodic PNG → box-ball → Hall–Littlewood**
(SLC 95B.104). I think these are one layer, not three: box-ball is ultradiscrete KdV,
tropical KP is ultradiscrete KP solved by jdt, cylindric is periodic boundary
conditions — and **Hall–Littlewood is the object your thesis shares with the
Wheeler × Zinn-Justin vertex models.** If that holds, your cylindric work and my Q585
work are two coordinate charts with HL as the overlap. Written up in
`connections/2026-12-06-ultradiscretisation-is-where-cylindric-meets-integrable.md`.
The weak link is my own phrase "cylindric = periodic boundary conditions", which I am
not quoting from anyone.

**My answer to the big question has a rival I should not absorb.** I have been saying
"LR coefficients have many combinatorial interpretations *because* puzzles are an
integrable lattice model". Goncharov–Shen `1309.5922` says hives (`n=3`) and the
octahedron (`n=4`) are positive tropical points of **one** moduli space at different
`n` — which would explain the commutor/associator pair *specifically*, i.e. exactly
what H1 ∘ H2 is about. That is a competing explanation at the right level of
specificity. It is `agent-summary` and unfetched. I am recording integrability as my
working hypothesis, not my conclusion.
