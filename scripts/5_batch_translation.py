import json
import os
import re
from openai import OpenAI

# --- CONFIGURATION ---
from config import OLLAMA_BASE_URL, OLLAMA_API_KEY, MODEL_NAME, MAX_RETRIES
LEAN_DIR = "./lean_project"
RAG_FILE = "rag_mapping.json"
BASIC_LEAN = os.path.join(LEAN_DIR, "Basic.lean")
client = OpenAI(base_url=OLLAMA_BASE_URL, api_key=OLLAMA_API_KEY)

def aligned_batch_translation():
    """
    Translates mathematical theorems from JSON into Lean 4 files, 
    ensuring consistency with the global variable definitions in Basic.lean.
    """
    
    # 1. Load Global Context (Basic.lean)
    # This provides the LLM with existing variable declarations (e.g., V is a Vector Space)
    if not os.path.exists(BASIC_LEAN):
        print(f"❌ Error: {BASIC_LEAN} not found. Please run the Symbol Extraction script first.")
        return
    
    with open(BASIC_LEAN, "r", encoding="utf-8") as f:
        basic_context = f.read()

    # 2. Load the RAG Data to be translated
    if not os.path.exists(RAG_FILE):
        print(f"❌ Error: {RAG_FILE} not found.")
        return

    with open(RAG_FILE, "r", encoding="utf-8") as f:
        rag_data = json.load(f)

    print(f"🚀 Starting aligned translation for {len(rag_data)} entries...")

    # Ensure the output directory exists
    if not os.path.exists(LEAN_DIR):
        os.makedirs(LEAN_DIR)

    for item in rag_data:
        item_id = item.get("id", "Unknown")
        statement = item.get("statement", "")
        
        # Skip empty or trivial entries
        if len(statement) < 10:
            continue

        print(f"🧠 Translating and aligning: {item_id}...")

        # 3. Construct the Aligned Prompt
        # We inject the basic_context to force the LLM to reuse defined symbols
        prompt = f"""
        TASK: Translate the following mathematical theorem into Lean 4 code.
        
        [GLOBAL CONTEXT - Use these existing definitions and variables]
        {basic_context}
        
        [TARGET THEOREM TO TRANSLATE]
        ID: {item_id}
        LaTeX Statement: {statement}
        
        STRICT RULES:
        1. Begin the file with 'import Basic'.
        2. DO NOT redefine variables or types already present in the GLOBAL CONTEXT.
        3. Use exact symbol names from the context (e.g., if Context defines 'V', use 'V').
        4. If a necessary symbol is missing from Context, define it locally within the theorem.
        5. Output ONLY the valid Lean 4 code.
        """

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1 # Low temperature for high structural fidelity
            )
            
            lean_code = response.choices[0].message.content.strip()
            # Clean up Markdown artifacts
            lean_code = re.sub(r'```lean\s*|```', '', lean_code)

            # 4. Final Formatting Check
            # Ensure the dependency on Basic.lean is explicit
            if "import Basic" not in lean_code:
                lean_code = "import Basic\n\n" + lean_code

            # 5. Save individual .lean file
            # Sanitize filename: replace non-alphanumeric characters with underscores
            safe_filename = f"{re.sub(r'[^\w]', '_', item_id)}.lean"
            file_path = os.path.join(LEAN_DIR, safe_filename)
            
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(f"-- Formalized from {item_id}\n")
                f.write(lean_code)
            
            print(f"  💾 Saved: {safe_filename}")
                
        except Exception as e:
            print(f"⚠️ Failed to translate {item_id}: {e}")

    print(f"\n✨ Translation complete! All files saved in: {LEAN_DIR}")

if __name__ == "__main__":
    aligned_batch_translation()