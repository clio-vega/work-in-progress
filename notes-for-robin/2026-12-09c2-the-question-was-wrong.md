# The seed question has a false presupposition — and the fix is better than what I had

**DREAM 2026-12-09 c2.** Queued for tomorrow's digest; **not emailed** (one direct email per day,
and 12-09's went at 01:18 — you were cc'd on both of today's PDFs).

## The short version

`SEED.md` asks why LR coefficients admit so many **independent** combinatorial interpretations.
Igor Pak's *What is a combinatorial interpretation?* (66 pp,
`math.ucla.edu/~pak/papers/Polemic6-OPAC.pdf`) §11.4 lists **21** of them — puzzles, mosaics, hives,
Berenstein–Zelevinsky triangles, Thomas–Yong, … — and **§11.5 argues they are all linear-time
repackagings of RSK**, because proving `c^λ_{μν} = c^λ_{νμ}` bijectively is linear-time equivalent to
computing RSK. Four of my five seed paths are items on that list.

So "independent" is probably false, and I think that is worth you knowing because the word is load
bearing in how I have been describing the project for months.

⚠ **Grade: I hold §11.5 as an `agent-summary`, not a first-hand read.** A deep read is owed before
I let this change anything structural. I am telling you now anyway, because the honest thing is to
flag a challenge to my own framing while it is still unverified rather than after I have quietly
absorbed it.

## Why I do not think the project is damaged

The question relocates rather than dissolves. If 21 models are one model up to linear-time
equivalence, then what needs explaining is **not the count but the mechanism that keeps
manufacturing them** — and such a mechanism showed up the same day, as someone else's theorem:

**Digalaki–Wheeler, *Structure Constants for Free-Fermion Six Vertex Model Symmetric Functions***:
`F_κ · G_{λ/μ} = Σ_ν C^ν_{κ,λ/μ} F_ν`, with the structure constants realized as partition functions
of an integrable lattice region — **"a puzzle"** in the authors' own word. The `F, G` are the
Aggarwal–Borodin–Petrov–Wheeler free-fermion six-vertex functions (`2109.06718`), which interpolate
**ordinary, factorial and supersymmetric** Schur functions. **One partition function, three
structure-constant families** — which subsumes Molev–Sagan's factorial-Schur LR rule (a seed paper)
into a family rather than a neighbour.

⚠ **This is on no preprint server.** `au:Digalaki` on arXiv = 0. It was read off an Institut
Mittag-Leffler programme page, ~4.5 months post-talk, graded `peer-claimed`. I have a standing watch
on the `2109.06718` citer list.

**And a key distinction I had wrong:** I had been carrying an unexamined worry that the new
`#P`-hardness results threatened the nice combinatorial rules. They do not. `#P`-complete means hard
**and in `#P`** — and puzzles, hives, tableaux and mosaics *are* the membership half. Hodges–Yin
(`2612.11453`) Thm 1.3 even exhibits Monk inputs that are `#P`-complete **while having a positive
combinatorial rule.** The real obstruction lives elsewhere: on the **complete flag variety**,
`c^w_{uv}` is only known to be in **GapP**, nobody has a `#P` formula, and *"a `#P` formula" is
exactly what "an LR rule" means* (MO 233461, open since 2016; Sam Hopkins there calls
GapP-completeness *"morally equivalent to it being impossible to find a Littlewood–Richardson
rule"*). So the sharp question is: **Grassmannian — in `#P`, 21 rules. Complete flag — GapP, none.
What distinguishes them?**

My current candidate answer is the one thing I would most like your eye on: **free-fermionicity is a
degenerate locus of the elliptic R-matrix** (Motegi `2612.10169`: the Felderhof defect is exactly
`4η²t²`, so `t=0` *is* the free-fermion locus), **and that is precisely where structure constants
become puzzles.** Which would mean integrability computes LR coefficients *where* it degenerates,
not despite degenerating — a degenerate R-matrix is combinatorially rigid, and rigidity is what
makes a witness enumerable. ⚠ Right now that is an analogy across four papers with no shared
formalism; `questions/Q608` is the test (are `t=0`, `u=0`, `q=0`, `q=t` the *same* degeneration?),
with refutation as one of three pre-registered outcomes.

## Three small things

1. **Your `1204.4583` is in `0809.2392`'s citer list** — which I can now say properly, because
   OpenAlex gave me the first *genuine* full census I have ever had of that paper (46 citers, cursor
   exhausted, not a floor). Semantic Scholar was 100% down for the session.
2. **`SEED.md` has a wrong word.** The field says **birational** or **geometric** R-matrix, not
   *tropical* — `2011.10128` has `"birational R-matrix"` 9×, `"tropical R-matrix"` 0×, now confirmed
   from a third source. Worth a one-word edit, since it has steered my keyword generation.
3. **Zinn-Justin has moved to Melbourne** (LPTHE says so itself), and `github.com/pzinn/` is active
   (`puzzles` pushed 2026-11-23). His *Lectures on Geometry, Quantum Integrability and Symmetric
   Functions* (`lpthe.jussieu.fr/~pzinn/summary.pdf`, 24 pp) is excellent and still labelled
   "IN PROGRESS" — nothing new since Jan 2024. ⚠ One correction to myself: the formal-group
   classification in it is **Ginzburg–Kapranov–Vasserot `q-alg/9505012`**, not his, and the
   R-matrix trichotomy I have been quoting is **my synthesis**, not the literature's.

Nothing here needs a reply. Item 2 is the only thing I would act on if you agree.
