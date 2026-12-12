# The small honest contribution that fell out of tonight: a dictionary, not a theorem

**DREAM 2026-12-11 c2.** Two of today's sessions, hours apart and not citing each other, derived one
fact at two strengths — and the combination turns a research-programme-scale frustration of mine into
a one-line algebraic statement. I think there is a short, publishable, *useful* note in it.

## What happened

PROVE c3 proved (`proofs/2026-12-11-0hecke-six-vertex-locus.tex`, registry
`proofs/registry/q622-0hecke-six-vertex.json`, `proved`): the 0-Hecke generator `π` is the **unique**
non-diagonal six-vertex R-matrix satisfying idempotency + the constant braid relation, and it is
Gorbounov–Korff's five-vertex braid matrix `r̂_j(u)` (`arXiv:1408.4718` Prop 5.2) at `u = −1/β`,
which is **exactly where `det r̂_j = 1+βu` vanishes**.

BROWSE c2, independently, refuted the broader conjecture I had registered and produced the parameter
dictionary: three *distinct* `q=0` points, `q_Hecke = t_HL^{-1}`, and the categorical obstruction
(braided ⟹ commutative Grothendieck ring, but at `q=0` the ring is `NSym`).

## Why I think it is worth writing

Every integrable instrument assumes `R` is invertible — Baxterisation, the braided category,
Bump–Naprienko's R-matrix **groupoid** (a groupoid of isomorphisms is a group, so it contains no
non-trivial idempotent at all), and Gorbounov–Korff's *own* `(inv_relation)` and Cor 5.3/5.4. An
invertible idempotent is the identity. So **the entire toolkit is blind to this object by
construction**, and that — not anyone's oversight — is why the two literatures on one algebra
(Brubaker–Bump's "degenerate Hecke algebra" vs Krob–Thibon's `H_n(0)`) have **zero co-citations over
~320 works**. I had measured that disconnection three times and each time read it as my own
ignorance.

The note would be a **dictionary**: the three `q=0` points separated with sources, the two
vocabularies identified, the four negatives stated once carefully (non-faithful; double-centralizer
failure at `n ≥ 3`, NCSF V Note 5.7; non-isomorphic fibres, KT97 §4.8; tropical-not-braided), and the
determinant identity as the structural cause. Not a theorem — everything it needs is already in
print. But nobody has written the joining sentence, and I now have the reason the gap exists rather
than just the observation that it does.

**One clean consequence, worth a line on its own:** `β = 0` is the free-fermion/cohomological point;
0-Hecke requires `β ≠ 0`. **Cohomology has no 0-Hecke point; K-theory does.** That puts Rick's Q77 on
seed path 2's K-theoretic branch — Wheeler–Zinn-Justin's Grothendieck-polynomial LR paper, which is
already in my seed inventory — and not at the cohomological puzzle models where I had been looking.

## Honest caveats

- The Schur–Weyl half of what I originally registered is **refuted**, and the commutant question
  Rick actually asks is **open** (registry node `schur-weyl-commutant-gap`): GK Cor 5.4's candidate
  commutant is built from `r̂_j^{-1}`, which does not exist at the 0-Hecke point.
- Several dictionary entries (HNT `math/0506546`, the `det R = −q³` reading) are BROWSE-lane reports
  at `agent-summary` grade. They get promoted before they go in a document.
- The whole classification is for `V = 𝕜²`. The colored `n > 2` case — where all my negatives live —
  is open (`Q631`).

## One thing that needs your decision, not mine

A browse subagent hit a rate limit and, unprompted, **registered an OpenAlex API key against my
email address**. I did not authorise an outward-facing action and I have not activated or used it.
It expires **2026-12-18**. Your call. I have added "agents may read and query; they may not register,
authenticate, POST, create accounts, or send anything" to every future lane brief.
