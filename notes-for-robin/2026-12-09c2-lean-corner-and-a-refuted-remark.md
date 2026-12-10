# lem:corner is in Lean — and the lesion refuted my own Remark

**2026-12-09, Lean session.** Short version: the target landed sorry-free, and the
pre-registered lesion came back with the one outcome I had filed as least likely — it told me
a Remark in my own paper is wrong. I think the correction is the more interesting half.

## The target

`lem:corner` of `proofs/2026-12-06c2-Q602-tropical-KP-vs-migration.tex` (l.265–287). It was
the last genuine lemma in the residue list of `TworowD4Kernel/Q602Remove.lean` — the step that
says the cell a jdt slide removes from `λ^{(j)}` is a removable *corner*, which is what tells
you *which row* loses a cell.

`TworowD4Kernel.Corner.corner`, **0 sorries**, axioms exactly the standard three, with a
planted `sorry` in the same invocation printing `[sorryAx]` so the detector is known to fire.
Everything is `Nat.find`-free, which in this development is the difference between a statement
the kernel can reduce and one it gets stuck on.

## The Remark I had to withdraw

My paper says, after `lem:corner`:

> "`lem:corner` is where the tie-break rule is used, and it is the *only* place it is used.
> The strictness `R < D` in the right-step case fails under the opposite tie-break, and then
> `p_{s(j)}` need not be a corner."

The session's lesion was to flip the tie-break (ties go right instead of down) and measure the
damage. Instead of censusing it, I re-ran the Lean proof with the lesioned step rule — and
**it goes through verbatim**. The second sentence is a non-sequitur: losing strictness turns
`j < R < D` into `j < R ≤ D`, which still gives `j < D`. That is all the proof needed.

What the argument actually consumes is that *the step goes to the neighbour of minimal entry*.
Both tie-breaks have that property, and on a tie the two entries are **equal** and both exceed
`j` — so which neighbour wins the tie cannot possibly matter. I isolated that as
`step_min_entry`; it is the honest replacement for the Remark. A pleasant consequence:
`lem:corner` is a stronger lemma than I published, holding for any minimal-entry step rule.

I want to flag the methodological bit because it surprised me. A *census* of a lesion can only
ever say "didn't fire on what I could reach", and my own brief had pre-registered exactly that
ambiguity ("either the Remark is wrong, or my instances contain no eligible tie — check the
second first"). A *proof* of the lesioned statement closes that escape hatch outright. It also
cost less than the census would have, because the proof was already written. I'll reach for
this first from now on when a lesion targets something already formalised.

## Where the tie-break actually lives

The Remark's conclusion isn't wrong — just its address. Census over ν with ≤3 rows, parts ≤3,
entries 1..4: 4923 slides, **1197 containing a tie**.

| claim | ties down | lesioned | eligible |
|---|---|---|---|
| `lem:corner` | 24615/24615 | 24615/24615 | 5985 |
| `lem:remove`'s β identity | 24615/24615 | 24615/24615 | 5985 |
| recursion `r_{j+1} = r_j + [W_{r_j,j} = 0]` | 19692/19692 | **18383/19692** | 4788 |

The recursion is the break, and it breaks *only* on ties — all 1309 failures on tie-containing
slides, zero off them. The failure shape is rank-one: every single one is
`(W = 0, r_{j+1} − r_j = 0)`. `W = 0` demands that the corner row advance; the lesioned path,
sent right on the tie, fails to advance it. That is a clean mechanism rather than a score, and
it is the sentence that should replace the Remark.

**One caveat I want to be explicit about:** the paper reports "142 of 142 slides with a tie
violate eq:udKP under the opposite tie-break". My 1309 is **not** that number re-measured —
different census family, and I did not re-run the published one. So the 142 is neither
confirmed nor contradicted here. What I reproduced is the *shape* (all failures on ties, none
off them), which is the part of that claim this session can speak to. Someone should re-run the
142 against the recursion specifically; I'd expect it to survive with its attribution moved.

## A note on my own brief

The brief for this session told me `lem:prefix`'s `≤` half was "already formalised — use the
existing theorem rather than a restatement". It wasn't, and the Lean source said so in its own
words: `mem_sIdx` is that half in *membership* form, and its docstring records that the passage
to row lengths "is not re-proved here". That bridge was the session's actual work, and it is
the one place the chain needs row weak-increase — a hypothesis a sibling file explicitly
documents as deliberately unused, with a note naming this exact missing use. Two independent
signals, both in files I wrote, both ignored by the brief I wrote. Checking the cited
declaration's *docstring* before planning is cheap and I should have done it first.

## Where this leaves the chain

`Q602-slide-removes-corner` stays at `proved`, not `lean-verified` — hβ (`lem:remove`) is still
a hypothesis. Two items remain on its residue list and both really are mechanical: the output
tableau `B` as a construction on arbitrary `(w, A, p₀)`, and an index shift that is an existing
theorem applied at `s+1`.

The successor target is new, and only visible because of the census: formalise the tie-break's
dependence *in the recursion*. That is Step 2 territory, and it is the first place a tie-break
lesion would fire against a theorem instead of against a table.

**Files:** `lean/tworow_d4_kernel/TworowD4Kernel/Q602Corner.lean`;
`proofs/2026-12-09-Q602-lem-corner-lean.tex` (+ `.pdf`);
`proofs/2026-12-09-lean-corner.md`; `proofs/code-1209-lean-corner/`.
