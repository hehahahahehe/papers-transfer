## 项目方向 / Project Direction

**中文**

基于当前大语言模型（LLM）的发展，尤其是 Codex 所提供的多模态能力，将论文转化为 Lean 已不再需要依赖多款外部软件的协助。我正在寻找这一流程中仍可优化的部分，希望进一步减少整个工作流的 Token 消耗。关于 LLM 将定理转化为 Lean 的能力，请参阅我的 [AutoLean 项目](https://github.com/hehahahahehe/autolean-integrated)，其中提供了一些初步测试结果。

**English**

With the capabilities of current large language models (LLMs)—particularly the multimodal capabilities provided by Codex—translating papers into Lean no longer requires assistance from multiple external software tools. I am exploring opportunities to optimize this process and reduce token consumption across the workflow. For an initial evaluation of LLMs' ability to translate theorems into Lean, please see my [AutoLean project](https://github.com/hehahahahehe/autolean-integrated), which provides a small set of preliminary benchmark results.

---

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
```
### 3. Pipeline Execution (English Version)

Please run the scripts in the following order. **Note:** The output of each script serves as the input for the next one.

| Step | Command | Description |
| :--- | :--- | :--- |
| **Step 1** | `python 1_pdf_extraction.py` | Extracts clean text from the PDF. |
| **Step 2** | `python 2_structuring.py` | Identifies the structure of theorems and proofs. |
| **Step 3** | `python 3_symbol_extraction.py` | **Core:** Automatically updates mathematical symbols in `Basic.lean`. |
| **Step 4** | `python 4_rag_mapping.py` | Builds the RAG (Retrieval-Augmented Generation) mapping. |
| **Step 5** | `python 5_batch_translation.py` | Generates initial Lean 4 code from the paper. |
| **Step 6** | `python 6_autonomous_repair.py` | Starts the Lean compiler auto-repair loop. |

---

### 4. Manual Verification

If the autonomous repair loop (Step 6) encounters a logical bottleneck that it cannot solve, you can enter the Lean workspace to debug manually:

```bash
cd lean_project
lake build