# Least square-and-triangular multipliers extending Johnson's proof of Ratushnyak's conjecture

**Authors:** Haobo Ma, Wenlin Zhang

We extend Johnson's proof (29 November 2026, OEIS A400520, revision #23) of Ratushnyak's conjecture that a(n)>0 (revision #22, COMMENT) by ordering all admissible products in five families along one Pell orbit. For each positive n, the first positive multiple of n in this list, divided by n, gives the least multiplier within at most n steps. We also give the exact minimum when the product itself must be both square and triangular.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25457045](https://doi.org/10.5281/zenodo.25457045)
- Concept DOI: [https://doi.org/10.5281/zenodo.25457044](https://doi.org/10.5281/zenodo.25457044)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [oeis-a400520-positive-square-triangular-multipliers](https://mathesis-omega-research.apps.chrono-ai.fun/papers/oeis-a400520-positive-square-triangular-multipliers?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Least square-and-triangular multipliers extending Johnson's proof of Ratushnyak's conjecture. Mathesis, version 1. https://doi.org/10.5281/zenodo.25457045

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6a50b8f5bb4f5bf8b46d270a2bca1ccc4a3e3f85/D5/S3/Arith/Congruence/SquareTriangularMultipliers.lean#L144) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6a50b8f5bb4f5bf8b46d270a2bca1ccc4a3e3f85/D5/S3/Arith/Congruence/SquareTriangularMultipliers.lean#L144) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6a50b8f5bb4f5bf8b46d270a2bca1ccc4a3e3f85/D5/S3/Arith/Congruence/SquareTriangularMultipliers.lean#L144) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/6a50b8f5bb4f5bf8b46d270a2bca1ccc4a3e3f85/D5/S3/Arith/Congruence/SquareTriangularMultipliers.lean#L144) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
