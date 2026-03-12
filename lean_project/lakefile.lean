import Lake
open Lake DSL

package «lean_project» where
  leanOptions := #[ ⟨`pp.unicode.fun, true⟩ ]

@[default_target]
lean_lib «LeanProject» where
  srcDir := "."  -- 告诉 Lean 源代码就在当前目录