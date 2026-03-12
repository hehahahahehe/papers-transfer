import json
import re
import os
from openai import OpenAI

# --- CONFIGURATION ---
from config import OLLAMA_BASE_URL, OLLAMA_API_KEY, MODEL_NAME, MAX_RETRIES
INPUT_FILE = "structured_paper.md"
TARGET_DIR = "./lean_project"
client = OpenAI(base_url=OLLAMA_BASE_URL, api_key=OLLAMA_API_KEY)

def extract_symbols_with_context():
    """
    Scans the structured Markdown to identify mathematical symbols 
    and their contextual definitions.
    """
    if not os.path.exists(INPUT_FILE):
        print(f"❌ Error: {INPUT_FILE} not found.")
        return {}

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    # Split by the specific headers generated in the previous step
    segments = re.split(r'--- STRUCTURED PAGE \d+ ---', content)
    segments = [s.strip() for s in segments if s.strip()]

    symbol_storage = {} # Format: { "V": [{"def": "Vector space", "page": 1}, ...] }

    print(f"🔍 Identified {len(segments)} segments. Starting symbol alignment scan...")

    for i, seg_text in enumerate(segments):
        current_page = i + 1
        print(f"⏳ Scanning Segment {current_page}...")

        prompt = f"""
        Extract all mathematical symbols and their semantic meanings from the following text.
        Return ONLY a JSON dictionary where keys are symbols and values are definitions.
        
        Example Output: {{"V": "A finite dimensional vector space over K", "K": "A field of characteristic not 2"}}
        
        TEXT:
        {seg_text[:2500]}
        """

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": prompt}],
                response_format={"type": "json_object"},
                temperature=0.1
            )
            page_symbols = json.loads(response.choices[0].message.content)
            
            for sym, defn in page_symbols.items():
                if defn and defn.lower() != "none":
                    if sym not in symbol_storage:
                        symbol_storage[sym] = []
                    # Avoid duplicate definitions for the same symbol on the same page
                    if not any(d['def'] == defn for d in symbol_storage[sym]):
                        symbol_storage[sym].append({"def": defn, "page": current_page})
        except Exception as e:
            print(f"  ⚠️ Skip segment {current_page} due to error: {e}")
            continue

    return symbol_storage


def generate_annotated_basic_lean(symbol_storage):
    """
    Converts extracted symbols into Lean 4 'variable' declarations 
    and saves them to Basic.lean.
    """
    if not os.path.exists(target_dir := PROJECT_ROOT if 'PROJECT_ROOT' in globals() else TARGET_DIR):
        os.makedirs(target_dir)
        print(f"📁 Created directory: {target_dir}")
    
    file_path = os.path.join(target_dir, "Basic.lean")

    print("🏗️  Generating annotated Basic.lean...")
    lean_lines = [
        "-- Global Context: Basic.lean",
        "-- This file contains universal variable declarations extracted from the paper.",
        "import Mathlib\n"
    ]
    
    for sym, records in symbol_storage.items():
        # Merge multiple definitions across different pages for the same symbol
        unique_defs = [f"{r['def']} (Page {r['page']})" for r in records]
        combined_def = " / ".join(unique_defs)
        
        prompt = f"""
        Convert this mathematical symbol definition into a formal Lean 4 'variable' declaration.
        Use Mathlib-compliant naming conventions where possible.

        Symbol: {sym}
        Meaning: {combined_def}
        
        Output ONLY the Lean code. 
        Example Output: variable {{V : Type u}} [AddCommGroup V] [Module K V]
        """
        
        try:
            res = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1
            )
            lean_code = res.choices[0].message.content.strip()
            # Remove Markdown code blocks if present
            lean_code = re.sub(r'```lean\s*|```', '', lean_code)
            
            # Append the Lean code with a comment referencing the original text
            lean_lines.append(f"{lean_code} -- Ref: {combined_def}")
        except Exception as e:
            print(f"  ⚠️ Failed to convert symbol {sym}: {e}")
            continue

    with open(file_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lean_lines))
    print(f"✨ Basic.lean generated successfully at: {file_path}")

if __name__ == "__main__":
    # Execute extraction and generation
    storage = extract_symbols_with_context()
    if storage:
        generate_annotated_basic_lean(storage)
    else:
        print("❌ Symbol extraction failed. Basic.lean was not created.")