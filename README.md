# Formalizing "On Rational Quadratic Cocycles" in Lean 4

This repository contains an automated pipeline designed to formalize mathematical results from research papers into **Lean 4**. The current example focus is on **"On Rational Quadratic Cocycles"** by **Lennart Gehrmann**.

## 📋 Overview
The project uses a 6-step Python pipeline and a local LLM (Ollama) to transform raw PDF content into verified Lean 4 code. The core strength of this tool is the **Iterative Repair Loop**, which uses the Lean compiler feedback to fix formalization errors.

## 📂 Project Structure
```text
.
├── 1_pdf_extraction.py      # PDF text cleaning
├── 2_structuring.py         # LaTeX-Markdown structuring
├── 3_symbol_extraction.py    # Global context (Basic.lean) generation
├── 4_rag_mapping.py         # Theorem/Proof JSON pairing
├── 5_batch_translation.py   # Initial Lean 4 formalization
├── 6_autonomous_repair.py    # Iterative proof repair via 'lake'
├── config.py                # LLM & Model configuration (API keys, etc.)
├── reset_project.py         # Utility to clear old data for new papers
├── input.pdf                # The source paper (Replace this for new projects)
└── lean_project/            # The Lean 4 project environment
    ├── lakefile.lean        # Lean package configuration
    └── Basic.lean           # Global variables and definitions