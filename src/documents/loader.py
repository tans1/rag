from pathlib import Path
import pdfplumber


ROOT = Path(__file__).resolve().parents[2]

def load_raw_document():
    pdf_path = ROOT / "data" / "naming_compounds.pdf"
    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            text += page_text + "\n"

    return text
