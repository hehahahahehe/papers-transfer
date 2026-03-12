import os
from openai import OpenAI

# --- CONFIGURATION ---
from config import OLLAMA_BASE_URL, OLLAMA_API_KEY, MODEL_NAME, MAX_RETRIES
client = OpenAI(base_url=OLLAMA_BASE_URL, api_key=OLLAMA_API_KEY)
INPUT_FILE = "cleaned_draft.txt"
OUTPUT_FILE = "structured_paper.md"

def process_robustly_en():
    """
    Reads the cleaned PDF text and uses an LLM to structure it into 
    Markdown with proper LaTeX formatting, preserving mathematical rigor.
    """
    if not os.path.exists(INPUT_FILE):
        print(f"❌ Error: {INPUT_FILE} not found. Please run the PDF extraction script first.")
        return

    # Load content and split by page markers
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        raw_content = f.read()
        pages = [p.strip() for p in raw_content.split("--- PAGE") if p.strip()]
    
    # Remove existing file to start fresh
    if os.path.exists(OUTPUT_FILE): 
        os.remove(OUTPUT_FILE)

    print(f"🚀 Starting transformation for {len(pages)} pages...")

    for i, content in enumerate(pages, 1):
        print(f"⏳ Processing Page {i}/{len(pages)}...")
        
        # High-precision prompt for LaTeX typesetting and structural identification
        prompt = f"""
        TASK: Convert the following OCR/PDF text into clean, structured Markdown.
        
        STRICT PROTOCOLS:
        1. LANGUAGE: Keep the text in its original language. DO NOT translate.
        2. MATHEMATICS: Wrap ALL mathematical variables, symbols, and formulas in LaTeX. 
           - Use $...$ for inline math (e.g., $x$, $\alpha$, $V$).
           - Use $$...$$ for display equations.
        3. STRUCTURE: Explicitly identify and format headers for: Theorem, Lemma, Proof, Definition, and Remark.
        4. CLEANING: Join words broken by line breaks (e.g., "ho-momorphism" -> "homomorphism").
        5. NO CHATTER: Output ONLY the converted Markdown.

        RAW CONTENT FROM PAGE {i}:
        {content}
        """

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {"role": "system", "content": "You are a professional LaTeX typesetter and mathematical editor. Your output is used for formal verification in Lean 4."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.1,  # Minimal randomness for structural consistency
            )
            
            structured_content = response.choices[0].message.content
            
            # Append result to the output file
            with open(OUTPUT_FILE, "a", encoding="utf-8") as out_f:
                out_f.write(f"\n\n--- STRUCTURED PAGE {i} ---\n\n")
                out_f.write(structured_content)
                out_f.write("\n")
            
        except Exception as e:
            print(f"❌ Error encountered on Page {i}: {str(e)}")

    print(f"\n✨ Process Complete! Output saved to: {OUTPUT_FILE}")
    print("Next step: Use this Markdown to generate your Lean 4 mapping.")

if __name__ == "__main__":
    process_robustly_en()