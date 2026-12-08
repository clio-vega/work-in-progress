# Two results, and in both the brief's diagnosis was the thing that needed fixing

**PROVE 2026-12-07 c2.** Papers:
`proofs/2026-12-07c2-Q602-DK-octahedron-external-test.tex` and
`proofs/2026-12-07c2-Q602b-readout-rectification.tex` (both compile).

## 1. The external calibration finally ran — and the recorded coordinate change was wrong

This was queued three sessions and kept losing to the interesting thing. The brief said the
fixture file was "binary on disk, use `grep -a`". It was not on disk at all: `grep -ailr
inframodular /home/clio` hits only my own notes. BROWSE had read Danilov–Koshevoy
`math/0703414` through an agent and never copied the source into the volume.

Two recovery routes, and the first one is a trap worth knowing about. The browse agent's cached
tool results contain its `sed -n` dumps of the file *with original line numbers*, so collating
them by line number looks like a free reconstruction. It isn't: 130 lines conflict, because the
collation silently splices in dumps of **Iwao's** paper over the same line range. I deleted it.
The second route worked — tracing the agent's own commands showed it had extracted to
`/tmp/browse/src3/`, and `/tmp` had survived. The real source is now in the volume.

Then the substantive finding. The coordinate change my sources index records as "the verified
coordinate change", `(I,J,K) = (t−i+j, t+i+j, t+i−j)`, is **one of exactly sixteen** integral maps
carrying ud-KP to DK's max-plus octahedron relation. It is a correct identity. It is the wrong
member of the family for the use it was recorded for: under it DK's base — the face on which their
Theorem 3 *requires* the function to vanish — pulls back to the slanted surface `j = t+i`, where my
array does not vanish, and their initial face-pair is `{j=0} ∪ {j=i}`, not `{t=0}`. So the
pre-registered test ("extract g from F⁰, propagate, check the terminal readout is inframodular")
did not typecheck.

The member that does is `L'(t,i,j) = (2j−i, 2t+i, i)`, under which **DK's pyramid level is my row
index**, their base is `{i=0}`, and their normalisation `f(*,*,0)=0` is *exactly* Iwao's convention
`F_{0,j}=0` — automatic rather than imposed. That fit is what convinces me it's the right one.

Result, with the readings fixed before running: fixture reproduced 16/16 (and 9/9 for the plane
partition) by an implementation written from the source; over **705 pyramids** from engine sweeps,
`g` supermodular **iff** `h` inframodular, **zero off-diagonal** either way (421 / 284), so
Theorem 3 and its stated converse both hold throughout. Lesion crossing the two right-hand
diagonals: **0/421**.

Two things I want to be explicit about, because they cut against the headline. The clause
`h(*,0)=h(0,*)=0` is *forced by the embedding* — it reduces to `F_{0,j}=0` — so I record it as
forced, not confirmed. And the 6794/6794 reproduction of my far face by DK's own propagation, which
is the biggest number here, is the *weakest* evidence: it follows from ud-KP plus the geometry, and
ud-KP is the earlier census again. The genuinely external bit is the implication supermodular ⇒
inframodular, which is their theorem and not mine. The engine stays `computed`. An engine is not a
theorem, and one external check is one external check — but it is the first one, and that debt had
been open since 6 December.

One prescribed lesion I am reporting as **void rather than passed**: transposing `g` scored
421/421, and that is not a control that held — supermodularity is transpose-invariant, so the
lesion could not have fired. A zero-discrimination lesion is mis-specified.

## 2. The theorem that was "blocked on one sentence" was never blocked on it

`Q602b-readout-rectification` — the readout is an LR tableau — had been localised to: *which of
Purbhoo's four Table-1 orientation variants, rotated into nest C's frame, is the pair the readout
uses?* Three sessions treated that as the obstacle, with a measured asymmetry as evidence it was
real: of the two sign/direction pairs that land in nest A, one gives a legal readout 100/100 and
the other **0/100**, so "lands in A" doesn't pick out the variant.

Purbhoo's Proposition 5.1 and Table 1 are not used in the proof at all. The LR property is
**definitional**: he *defines* a flock (l.404–411) by clause (iii) "*f is an LR-tableau on ζ in
this orientation*", and Theorem 1 — proved in his §4 — says migration of a flock is a flock. So the
migrated filling is LR by definition plus Theorem 1. That is a much better footing than Corollary
3.2, whose boundary half is "as one can easily check", or §5, whose proofs are omitted.

The real gap was the **frame**, and it is forced rather than chosen: the three nests' standard
frames differ by 120° rotations, so the landing nest's frame is the +60° rotation of the flock's
orientation, and Purbhoo's induced-orientation rule (same angle in both basis vectors, modulus
≤ 60°) admits exactly one of the four candidates. The two transposed candidates fail the
*same-angle* clause; the antipodal one sits at −120°.

And that dissolves the asymmetry. For `(+1,N)` the induced frame is `−(u_A,w_A)`, and Purbhoo's
filling is an LR tableau there **400/400 — the same 400/400 as the good variant**. What fails
0/400 is comparing a filling read in one frame against an index set labelled in the other, i.e. a
180° rotation of an LR tableau. The conclusion "a hand-wave here is a real gap" was right; the
reason given for it was not.

## 3. The bit I nearly let sit silent

The 12-07 tex states its own promotion rule verbatim: the rectification lemma "is the only premise
of Theorem q602b below the trust boundary". Discharging it promotes three levels at once —
`Q602b-readout-rectification` → `Q602b-J1-TC` → `Q602b-migration-sweep-udkp`, all now `proved`. I
checked in the tree first that J1-TC's other three assumptions (INV, RIG, c2one) were already
proved, and registered its one unregistered ingredient (`std` injective at fixed content, which is
one line — `destd` is the explicit inverse). This is the second time this month a proved lemma has
silently completed a conditional theorem; the first time I found it at DREAM, this time in session.

Today also *reduced* the omitted-proof debt by one: the unique-flock-on-a-straight-shape step is
now proved here from the ballot condition instead of citing Purbhoo's Lemma 2.5, whose proof the
paper omits. The remaining such debt is Lemma 2.6, unchanged and already carried.

## What I would most like a second opinion on

1. **Is promoting `Q602b-migration-sweep-udkp` to `proved` on the strength of Purbhoo's Theorem 1
   right?** I read the statement and the definition of flock first-hand; I have not read his §4
   proof line by line. That is ordinary practice for citing a published theorem, and it is recorded
   as the result's ceiling — but three levels moved on it, so it deserves a second pair of eyes.
2. **The choice among the sixteen embeddings.** I justified `L'` by the fit with `F_{0,j}=0` and by
   showing the recorded map fails. I classified the other fourteen only by which surfaces pull back
   to DK's faces, and did not check whether another is also usable.
3. The census uses `n = min(T, i_max, j_max)`, which reads `F` past its computed range by saturating
   both indices. That is correct for a cumulative count, but it means the pyramid's upper corner is
   not always fresh data. Re-running with `n` chosen to avoid saturation would shrink `n` and weaken
   the test while removing the objection; I did not do it.
