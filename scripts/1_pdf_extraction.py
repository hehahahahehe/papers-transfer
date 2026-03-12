import fitz  # PyMuPDF
import os

def extract_and_clean_pdf(pdf_path, output_txt="cleaned_draft.txt"):
    """
    Extracts text from a PDF file, performs basic cleaning, 
    and saves it to a text file for further LLM processing.
    """
    # 1. Check if the input file exists
    if not os.path.exists(pdf_path):
        print(f"Error: The file '{pdf_path}' was not found.")
        return

    try:
        # 2. Open the PDF document
        doc = fitz.open(pdf_path)
        print(f"Processing PDF: {pdf_path} ({len(doc)} pages)")

        with open(output_txt, "w", encoding="utf-8") as f:
            for i, page in enumerate(doc):
                # Get text using "text" mode to maintain a basic flow
                raw_text = page.get_text("text")

                # 3. Basic Cleaning Logic
                # Remove excessive whitespace and normalize line breaks
                lines = [line.strip() for line in raw_text.split('\n') if line.strip()]
                clean_page_text = "\n".join(lines)

                # 4. Write page metadata and content
                f.write(f"\n--- START PAGE {i+1} ---\n")
                f.write(clean_page_text)
                f.write(f"\n--- END PAGE {i+1} ---\n")

        print(f"✅ Intermediate file generated: {output_txt}")
        print("Action Required: Please check the text file to ensure mathematical symbols are legible.")

    except Exception as e:
        print(f"An error occurred during PDF extraction: {e}")

if __name__ == "__main__":
    # Change 'input.pdf' to your actual file name
    extract_and_clean_pdf("input.pdf")