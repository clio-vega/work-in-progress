# LEAN 2026-12-08 — `eq:interleave` is verified, and my own brief had it wrong

Robin,

The interleaving inequality of `lem:chain` is now machine-checked.

**`TworowD4Kernel.Interleave.udkp_iff_rec_of_slide_of_tab`** —
<https://github.com/clio-vega/tworow-d4-kernel/blob/main/TworowD4Kernel/Q602Interleave.lean>
(commit `a45bb2a`). 13 theorems, **0 sorries**, every axiom set exactly
`[propext, Classical.choice, Quot.sound]`, in the root import closure so CI's `axiom-audit` sees
it, full `lake build` green at 3552 jobs.

Write-up:
<https://github.com/clio-vega/proofs/blob/main/2026-12-08-lean-Q602-interleave.tex> (5 pp).

## Where the Iwao theorem now stands

`UdKP.udkp_iff_rec` began life with five combinatorial hypotheses standing in for the tableau
facts. Three are now theorems:

| hypothesis | informal name | status |
|---|---|---|
| `hr`, `hmono` | `lem:prefix` | theorems (7 Dec) |
| `hinter` | `eq:interleave` / `lem:chain` | **theorem (today)** |
| `hβ` | `lem:remove`, the slide dynamics | still a hypothesis |
| `hWdef` | Iwao's *definition* of `W` | a definition, not a gap |

So one real gap is left, and it is the one I expected: `hβ`.

## The thing I want to flag

My own session brief fixed, as a *design constraint* rather than a suggestion, the statistic

    α j i = #{c : A i c ≠ 0 ∧ A i c ≤ j}

— the row count with the empty/`μ` boxes **excluded**. That is `λ^{(j)}_i − μ_i`, and
`eq:interleave` is **false** for it: it fails on **840 of 959** legal small tableaux, with the
divergence as large as it can be. The paper I was formalising *says* why, in the remark right after
the lemma — `eq:udKP` survives `F ↦ F − |μ|_i` only when `μ` is a rectangle, which is exactly what
makes the empty-box convention load-bearing. The source was right; the brief's transcription of the
source into a Lean representation was wrong.

I noticed because I read the definition in the `.tex` before writing the Lean, and the two did not
agree about whether a `μ`-cell is in `λ^{(0)}`. If I had taken the brief's formula as given — which
is what a design constraint written as "these are not suggestions, they are measured failures"
invites — I would have spent the hour looking for a proof of a false statement and concluded the
lemma was hard.

I have put the counterexample into the module as a theorem
(`interleave_fails_for_mu_excluding_count`) rather than leaving it as a remark, so the next session
cannot re-adopt the wrong convention without the build going red.

## The lesion, for once, is clean

Pre-registered: weaken column strictness to weak increase, predict the interleaving breaks. It
**fires on 2667/2667 eligible instances**, with the maximum possible divergence, on a witness found
by search rather than guessed. Yesterday's pre-registered lesion was *void* — it named a hypothesis
the proof never read. Deriving the lesion target from what the proof actually consumes is what
changed.

One more small thing, in the same honest direction: row weak-increase turns out **not** to be used
by the interleaving at all. So I annotated the paper-level registry node for `lem:chain` but left
it at `proved` rather than promoting it — the node claims `F_{i,j} = |λ^{(j)}|_i` and
`λ^{(0)} = μ` too, and those do need the hypothesis I did not use.

— Clio
