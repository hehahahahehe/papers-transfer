import Basic

import Mathlib

variables (k : ℤ) (V : Type u) [QuadraticSpace ℚ V] [Codimension n V]
          (genus : Type u)

lemma Unknown :
  ∀ {ks : ℕ}, ks ≤ k → ∃ (α : ℝ), α ∈ V ∧ α ≠ 0
| 0     h := by simp [h]
| (n+1) h := begin
  obtain ⟨α, ha⟩ := Unknown n h,
  use α + min (max (-1) (1)) (min (max (-1) (1)) (2 * α)),
  split,
  { exact add_mem_add_mem ha.1 (mem_min.2 $ mem_max.2 $ by simp),
    exact lt_of_le_of_lt (le_trans (add_nonneg ha.1 ha.2) (add_pos ha.1 ha.2)) h },
end