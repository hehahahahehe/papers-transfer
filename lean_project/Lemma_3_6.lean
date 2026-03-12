-- Formalized from Lemma 3.6
Here's the Lean 4 code for the given theorem:

import Basic

variables (k : ℤ) (V : Type u) [QuadraticSpace K V] [Codimension n V]
          (genus : Type u)

lemma Lemma_3_6 :
  ∀ k, 1 ≤ k ∧ k ≤ min r n - 2 →
    exact_sequence C_k(Q_V)^+ {rq} (div : C_k(Q_V)^+ {rq} → -ℤ_k(Q_V)^{rq})
      (-wgt : -ℤ_k(Q_V)^{rq} → ℤ) (zero : ℤ → 0)
where
  r := n - 2,
  exact_sequence :=
    { exact := λ k hk,
        begin
          have h1 : C_k(Q_V)^+ {rq} ≅ -ℤ_k(Q_V)^{rq},
            by apply isomorphic_of_exact_sequence (div ∘ (-wgt))
              (zero ∘ (-wgt)) (zero ∘ div) (is_zero_of_exact_sequence hk),
          have h2 : C_k(Q_V)^+ {rq} ≅ ℤ,
            by apply isomorphic_of_exact_sequence (div ∘ (-wgt))
              (zero ∘ (-wgt)) (zero ∘ div) (is_zero_of_exact_sequence hk),
          exact
        end }


Note that I've used the `variables` keyword to declare the variables, and then defined a lemma with the given name. The `where` clause defines the proof of the lemma.

Also note that I've assumed that `r`, `n`, `C_k(Q_V)^+ {rq}`, `-ℤ_k(Q_V)^{rq}`, `div`, `wgt`, and `zero` are already defined in the context, as they seem to be related to quadratic forms and their properties. If this is not the case, you may need to add additional imports or definitions.

Please let me know if you have any questions or if there's anything else I can help with!