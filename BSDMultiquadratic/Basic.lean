/-
The definitions `HasMeromorphicContinuation` and `WeakBSD` below are copied, in the namespace
`BSDMultiquadratic`, from the comparator statement `BSD.lean` of OpenAI's formal development
(github.com/openai/math, lean/ComparatorChallenges/BSD.lean), which carries this notice:

  Copyright 2026 The Formal Conjectures Authors.
  Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file
  except in compliance with the License. You may obtain a copy of the License at
  https://www.apache.org/licenses/LICENSE-2.0
  Unless required by applicable law or agreed to in writing, software distributed under the
  License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND,
  either express or implied. See the License for the specific language governing permissions
  and limitations under the License.

The theorem `weakBSD_of_twists` is new (D. Bhattacharjee, "Proof of the Birch and
Swinnerton-Dyer Rank Conjecture over Multiquadratic Fields").
-/
module

public import Mathlib

@[expose] public section

namespace BSDMultiquadratic

/-- The $L$-series of `E` has the meromorphic continuation `L` if `L` is meromorphic on
$\mathbb{C}$ and agrees with `E.LSeries` on $\operatorname{Re} s > 3/2$. -/
def HasMeromorphicContinuation {K : Type*} [Field K] [NumberField K]
    (E : WeierstrassCurve K) (L : ℂ → ℂ) : Prop :=
  Meromorphic L ∧ ∀ s : ℂ, 3 / 2 < s.re → L s = E.LSeries s

/-- Weak BSD over a number field: the $L$-series has a meromorphic continuation whose order
at `1` equals the Mordell–Weil rank. For `K = ℚ` this is the statement that OpenAI proves as
`WeierstrassCurve.Affine.Rat.weakBSD`. -/
def WeakBSD {K : Type*} [Field K] [NumberField K] [DecidableEq K]
    (E : WeierstrassCurve.Affine K) : Prop :=
  ∃ L : ℂ → ℂ, HasMeromorphicContinuation E L ∧
    meromorphicOrderAt L 1 = Module.finrank ℤ E.Point

/-- **Weak BSD over `K` from weak BSD for twists over `ℚ`.**

Let `E` be an elliptic curve over a number field `K` and `Et i` finitely many curves over `ℚ`.
If weak BSD holds for every `Et i`, if the $L$-series of `E` is the product of the
$L$-series of the `Et i` on $\operatorname{Re} s > 3/2$, and if the rank of `E(K)` is the sum of
the ranks of the `Et i(ℚ)`, then weak BSD holds for `E`.

For `E` the base change of a curve over `ℚ` to a multiquadratic field `K`, and `Et i` its
twists by the characters of `Gal(K/ℚ)`, the second hypothesis is Theorem 3.1 of the paper and
the third is Theorem 4.1; both are proved there and are not formalized here. The first is
OpenAI's rank theorem over `ℚ`, applied to each twist. -/
theorem weakBSD_of_twists {K : Type*} [Field K] [NumberField K] [DecidableEq K]
    (E : WeierstrassCurve.Affine K) {ι : Type*} [Fintype ι]
    (Et : ι → WeierstrassCurve.Affine ℚ)
    (hQ : ∀ i, WeakBSD (Et i))
    (hfac : ∀ s : ℂ, 3 / 2 < s.re → E.LSeries s = ∏ i, (Et i).LSeries s)
    (hrank : Module.finrank ℤ E.Point = ∑ i, Module.finrank ℤ (Et i).Point) :
    WeakBSD E := by
  choose Lt hcont hord using hQ
  refine ⟨∏ i, Lt i, ⟨Meromorphic.prod (fun i _ ↦ (hcont i).1), fun s hs ↦ ?_⟩, ?_⟩
  · rw [Finset.prod_apply, hfac s hs]
    exact Finset.prod_congr rfl (fun i _ ↦ (hcont i).2 s hs)
  · rw [meromorphicOrderAt_prod (fun i _ ↦ (hcont i).1 1), hrank]
    simp only [hord, Nat.cast_sum]

#print axioms weakBSD_of_twists

end BSDMultiquadratic
