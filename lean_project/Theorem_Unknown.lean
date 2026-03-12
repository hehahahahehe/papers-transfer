import Basic

import Mathlib.LinearAlgebra.Matrix
import Mathlib.Algebra.GroupWithZero

open_locale classical

variables (k : ℕ) (V : Type*) [QuadraticSpace ℤ V] [Codimension k V]
          (genus : Type*) (mul : ℝ → ℝ → ℝ)
          (add : ℕ → ℕ → ℕ) (sub : ℕ → ℕ → ℕ) (eq : Prop)
          (gt : Prop) (lt : ℕ → ℕ → Prop)

variables (∀ {α β}, α ⊃ β → β ⊃ α) [Subset V V]
           (A B : Type*) [Group A] [Subgroup B A]

variable (∝ : ℝ → ℝ)

theorem TheoremUnknown :
  ∀ (C : Matrix ℤ k k) (h : C.is_positive_definite),
    ∃ (f : FormalSeries), f.weight_homomorphism = C :=
by
  intro C h
  exists (FormalSeries.of_matrix C)