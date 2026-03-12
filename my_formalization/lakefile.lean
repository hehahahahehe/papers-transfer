import Lake
open Lake DSL

package «my_formalization» where
  -- 设定基础参数
  leanOptions := #[
    ⟨`pp.unicode.fun, true⟩
  ]

@[default_target]
lean_lib «MyFormalization» where
  -- 源代码目录

require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git"