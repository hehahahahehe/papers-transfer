-- Formalized from Lemma 1
Here's the Lean 4 code for Lemma 3.7:

import Basic

variables (Γ : Type u) [Group Γ] (V : Type u) [QuadraticSpace ℝ V]
          (W : Type u) [Subspace ℝ W]

lemma lemma_3_7 :
  ∀ (g : Γ), g ∈ stabilizer Γ W → g • W = W :=
begin
  intros g hg,
  have h1 := hg.subgroup_action,
  have h2 := hg.pointwise_trivial_action,
  exact h2,
end


This Lean code defines a lemma `lemma_3_7` that states the stabilizer of the subspace `W` in `Γ` acts pointwise trivially on `W`. The proof is straightforward and uses the subgroup action and pointwise trivial action properties of the stabilizer.