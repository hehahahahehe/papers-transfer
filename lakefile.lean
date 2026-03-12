import Lake
open Lake DSL
package "paper_prover" where
  -- Settings

require mathlib from git "https://github.com/leanprover-community/mathlib4.git"
require repl from git "https://github.com/leanprover-community/repl.git"

@[default_target]
lean_lib PaperProver where
  -- Settings