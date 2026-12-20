# Proof of the Birch and Swinnerton-Dyer Rank Conjecture over Multiquadratic Fields

Deep Bhattacharjee

This repository holds the paper, its computations and its formal statements in Lean 4.

For an elliptic curve E over ℚ and a multiquadratic field K = ℚ(√d₁, …, √d_k), the paper proves that

  ord_{s=1} L(E/K, s) − rank E(K) = Σ_χ ( ord_{s=1} L(E^χ, s) − rank E^χ(ℚ) ),

the sum over the characters χ of Gal(K/ℚ), where E^χ is the quadratic twist of E cut out by χ.
Every term on the right is the defect of the rank conjecture for a curve over ℚ. With the rank
theorem over ℚ (OpenAI, 19 December 2026, not yet refereed), the rank conjecture therefore holds
over every multiquadratic field. This is the step from ℚ to multiquadratic fields, as the
passage from Dedekind zeta functions to Artin L-functions in the paper of D. Bhattacharjee and
U. Bhattacharya on the Riemann hypothesis (Preprints 202606.1350, repository anaxia-research/liouville-energy-rh).

## Results

| Construction | Result | In the paper | Lean |
| --- | --- | --- | --- |
| Deep Bhattacharjee | The defect is additive over a multiquadratic field (Theorem A) | Theorems 3.1, 4.1, A | The deduction of weak BSD over K from weak BSD for the twists, given the factorization and the rank decomposition: `BSDMultiquadratic.weakBSD_of_twists`. The factorization (Theorem 3.1) and the rank decomposition (Theorem 4.1) are new mathematics proved in the paper, not formalized in Lean. |
| Deep Bhattacharjee | Rank conjecture over every multiquadratic field, from the rank theorem over ℚ; unconditionally when every twist has analytic rank at most one (Corollary 1.1) | Corollary 1.1 | `weakBSD_of_twists` with `hQ` supplied by OpenAI's `WeierstrassCurve.Affine.Rat.weakBSD` |
| Deep Bhattacharjee | Abelian varieties isogenous to products of elliptic curves (Theorem B) | Theorem B | New mathematics proved in the paper, not formalized in Lean |
| Deep Bhattacharjee | Parity of the rank, and rank E(ℚ) < ¼ log N + √(2 log N) + 13/10 (Theorem C) | Theorem C, Theorem 6.2 | New mathematics proved in the paper, not formalized in Lean |
| Deep Bhattacharjee | Four curves over ℚ(√−1, √5): ranks, analytic orders and bounds of the twists (Table 1) | Section 7 | `computations/twists.py` (PARI) |

## Layout

- `paper/` — `main.tex` and `main.pdf`.
- `BSDMultiquadratic/Basic.lean` — the definitions `HasMeromorphicContinuation` and `WeakBSD`,
  copied from OpenAI's comparator statement `BSD.lean` (Apache License 2.0, notice in the file),
  and the theorem `weakBSD_of_twists`.
- `lakefile.toml`, `lean-toolchain` — Lean 4.34.1 and the Mathlib revision
  `d13f23b723b8a846827a245b89c10fc7d3f11612` pinned by OpenAI's development, so that
  `WeakBSD` here is the same statement as theirs.
- `.github/workflows/lean.yml` — builds the Lean library on every push.
- `computations/` — `twists.py` and its output `twists.json`.

## Building

```
lake exe cache get
lake build
```

`weakBSD_of_twists` uses only Mathlib. The rank theorem over ℚ enters as its hypothesis `hQ`;
to discharge it, build against OpenAI's library (github.com/openai/math, `lean/`), which proves
`WeierstrassCurve.Affine.Rat.weakBSD`.

## Status

The paper's results depend on the rank theorem over ℚ only through Corollary 1.1 and the
statements that use it; Theorem A, Theorem B, Theorem C(i) as a statement about orders, and
Theorem C(ii) are unconditional. The leading coefficient of L(E/K, s), fields whose Galois group
is not of exponent 2, and the conjectures of Beilinson, Bloch and Kato are outside the argument
(Section 8 of the paper).
