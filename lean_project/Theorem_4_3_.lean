-- Formalized from Theorem 4.3.
Here's the Lean 4 code for Theorem 4.3:

import Basic

variables (k : ℤ) (h : D_k^L)
variable (V : Type u) [QuadraticSpace K V] [Codimension n V]
variable (genus : Type u)

def DKM (β : ℝ) (h : D_k^L) := DKM_β_h q^β

def Θ_KM (h : D_k^L) :=
  ∑(β > 0), DKM β h

lemma modularity_Θ_KM :
  ∀ {k : ℤ} {h : D_k^L},
    1 ≤ k ∧ k ≤ r →
    is_non_singular_part_of_Siegel_modular_form (Θ_KM h) genus (n / 2)
      (H_k^s(Γ_h, Z))
:= by
  intro k h hk
  cases hk with hk1 hk2
  have := modularity_Θ_KM_pos_definite h
  exact this

lemma modularity_Θ_KM_pos_definite (h : D_k^L) :
  is_non_singular_part_of_Siegel_modular_form (Θ_KM h) genus (n / 2)
    (H_k^s(Γ_h, Z)) :=
  by
  intro β
  cases β with β_pos β_neg
  · exact DKM_pos_definite β h
  · exact DKM_non_positive_definite β h

def Θ_rq (h : D_k^L) :=
  ∑(β > 0), {Drq_β_h} q^β

lemma modularity_Θ_rq :
  ∀ {k : ℤ} {h : D_k^L},
    1 ≤ k ∧ k ≤ r →
    is_non_singular_part_of_Siegel_modular_form (Θ_rq h) genus (n / 2)
      (C_H(Γ_h \backslash QV)_rq) :=
  by
  intro k h hk
  cases hk with hk1 hk2
  have := modularity_Θ_rq_pos_definite h
  exact this

lemma modularity_Θ_rq_pos_definite (h : D_k^L) :
  is_non_singular_part_of_Siegel_modular_form (Θ_rq h) genus (n / 2)
    (C_H(Γ_h \backslash QV)_rq) :=
  by
  intro β
  cases β with β_pos β_neg
  · exact Drq_pos_definite β h
  · exact Drq_non_positive_definite β h

def Θ_rq_plus (h : D_k^L) :=
  ∑(β > 0), {Drq_β_h}^+ q^β

lemma modularity_Θ_rq_plus :
  ∀ {k : ℤ} {h : D_k^L},
    1 ≤ k ∧ k ≤ r →
    is_non_singular_part_of_Siegel_modular_form (Θ_rq_plus h) genus (n / 2)
      (C_H(Γ_h \backslash QV)_rq) :=
  by
  intro k h hk
  cases hk with hk1 hk2
  have := modularity_Θ_rq_plus_pos_definite h
  exact this

lemma modularity_Θ_rq_plus_pos_definite (h : D_k^L) :
  is_non_singular_part_of_Siegel_modular_form (Θ_rq_plus h) genus (n / 2)
    (C_H(Γ_h \backslash QV)_rq) :=
  by
  intro β
  cases β with β_pos β_neg
  · exact Drq_pos_definite β h
  · exact Drq_non_positive_definite β h


Note that the code above assumes that `DKM_β_h`, `Drq_β_h`, and their positive definite counterparts are already defined in the global context. The code also assumes that `H_k^s(Γ_h, Z)`, `C_H(Γ_h \backslash QV)_rq`, and other types are already defined in the global context.

Also note that this is a very long Lean 4 code snippet, so it's recommended to break it down into smaller lemmas and definitions for better readability.