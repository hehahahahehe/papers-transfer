import json
import re
import os
from openai import OpenAI

# --- CONFIGURATION ---
from config import OLLAMA_BASE_URL, OLLAMA_API_KEY, MODEL_NAME, MAX_RETRIES
INPUT_FILE = "structured_paper.md"
OUTPUT_FILE = "rag_mapping.json"
client = OpenAI(base_url=OLLAMA_BASE_URL, api_key=OLLAMA_API_KEY)

def robust_md_to_json_en():
    """
    Parses the structured Markdown file into a JSON RAG mapping.
    Groups Theorems with their respective Proofs and cleans LaTeX formatting via LLM.
    """
    if not os.path.exists(INPUT_FILE):
        print(f"❌ Error: {INPUT_FILE} not found.")
        return

    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        full_text = f.read()

    # 1. PHYSICAL CHUNKING
    # Split text whenever a keyword (Theorem, Lemma, etc.) appears at the start of a line/header
    pattern = r'\n(?=(?:\#+\s+)?(?:Theorem|Lemma|Definition|Corollary|Proposition|Proof))'
    chunks = re.split(pattern, full_text, flags=re.IGNORECASE)
    chunks = [c.strip() for c in chunks if len(c.strip()) > 10]
    
    print(f"📦 Identified {len(chunks)} raw text blocks. Starting logical merge...")

    final_data = []
    current_item = None

    for chunk in chunks:
        # Extract the first line to determine the block type
        lines = chunk.split('\n')
        header = lines[0].upper()
        
        is_statement = any(k in header for k in ["THEOREM", "LEMMA", "DEFINITION", "COROLLARY", "PROPOSITION"])
        is_proof = "PROOF" in header

        if is_statement:
            # If there was a previous item pending, save it before starting a new one
            if current_item:
                final_data.append(current_item)
            
            # Extract numerical ID (e.g., 2.1.3) using regex
            id_match = re.search(r'\d+[\.\d]*', header)
            id_val = id_match.group(0) if id_match else "Unknown"
            
            # Determine type
            type_val = "Theorem"
            for k in ["Lemma", "Definition", "Corollary", "Proposition"]:
                if k.upper() in header:
                    type_val = k
                    break
            
            current_item = {
                "id": f"{type_val} {id_val}",
                "statement": chunk,
                "proof": "",
                "status": "extracting"
            }
            
        elif is_proof and current_item:
            # If it's a proof and we have an active theorem, attach the proof
            current_item["proof"] = chunk
            current_item["status"] = "completed"
            final_data.append(current_item)
            current_item = None
            
        else:
            # Handle orphaned text or multi-block statements (cross-page breaks)
            if current_item and current_item["status"] == "extracting":
                current_item["statement"] += "\n\n" + chunk

    # Cleanup: Add the last item if it didn't have a proof
    if current_item:
        current_item["status"] = "missing_proof"
        final_data.append(current_item)

    print(f"🧬 Logical merge complete. Found {len(final_data)} mathematical propositions.")
    print(f"🧠 Starting AI-assisted refinement with {MODEL}...")

    refined_data = []

    # 2. AI REFINEMENT LOOP
    for item in final_data:
        print(f"  ✨ Refining: {item['id']}...")
        
        prompt = f"""
        TASK: Convert the following mathematical text into a clean JSON object.
        Ensure all LaTeX is properly escaped and formatted.

        [SOURCE TEXT]
        Statement: {item['statement']}
        Proof: {item['proof']}

        [JSON SCHEMA]
        {{
          "id": "{item['id']}",
          "statement": "The LaTeX formatted statement text",
          "proof": "The LaTeX formatted proof text (or empty string if none)"
        }}
        
        Output ONLY valid JSON.
        """
        
        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": prompt}],
                response_format={"type": "json_object"}
            )
            
            refined_item = json.loads(response.choices[0].message.content)
            refined_data.append(refined_item)
            
        except Exception as e:
            print(f"  ⚠️ Refinement failed for {item['id']}: {e}")
            # Fallback to unrefined data if LLM fails
            refined_data.append({
                "id": item["id"],
                "statement": item["statement"],
                "proof": item["proof"]
            })

    # 3. SAVE TO DISK
    with open(OUTPUT_FILE, "w", encoding="utf-8") as jf:
        json.dump(refined_data, jf, indent=4, ensure_ascii=False)
    
    print(f"\n✨ Success! Generated {OUTPUT_FILE} with {len(refined_data)} entries.")

if __name__ == "__main__":
    robust_md_to_json_en()