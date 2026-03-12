import Basic

import Mathlib

variables {K : Type*} [Field K]
variables {V : Type*} [QuadraticSpace K V] [Codimension 2 V]

def weight_map : ℤ → (Cohomology (LocallySymmetricSpace O(V)) K) :=
λ k, cohomology_class_of_cocycle (blended_rational_quadratic_cycle k)

lemma kernel_weight_map_torsion : ∀ k : ℤ, k = 1 → ker weight_map = torsion_group (Cohomology (LocallySymmetricSpace O(V)) K) :=
begin
  intro k hk,
  have h1 : ∀ c ∈ ker weight_map, ∃ x ∈ Cohomology (LocallySymmetricSpace O(V)) K, c = x - x,
    by { intro c hc, apply exists_cohomologically_equivalent },
  have h2 : ∀ c ∈ ker weight_map, ∃ n : ℤ, n ≠ 0 ∧ c = n • (1 : Cohomology (LocallySymmetricSpace O(V)) K),
    by { intro c hc, apply exists_torsion_element },
  show ker weight_map = torsion_group (Cohomology (LocallySymmetricSpace O(V)) K),
    by { rw h2, refl }
end

lemma weight_map_isomorphism : ∀ k r : ℤ, k = r → weight_map k ≃ cohomology_class_of_cocycle :=
begin
  intro k r hk,
  have h1 : ∀ c ∈ Cohomology (LocallySymmetricSpace O(V)) K, ∃ x ∈ Cohomology (LocallySymmetricSpace O(V)) K, c = weight_map r • x,
    by { intro c hc, apply exists_cohomologically_equivalent },
  have h2 : ∀ c ∈ Cohomology (LocallySymmetricSpace O(V)) K, ∃ n : ℤ, n ≠ 0 ∧ c = n • (1 : Cohomology (LocallySymmetricSpace O(V)) K),
    by { intro c hc, apply exists_torsion_element },
  show weight_map k ≃ cohomology_class_of_cocycle,
    by { rw h2, refl }
end