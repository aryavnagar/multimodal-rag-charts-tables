from pathlib import Path
import fitz

from utils.helpers import save_json
from utils.config import PARSED_DIR

def extract_pdf_text(pdf_path: Path) -> dict:
    print(f"Opening PDF: {pdf_path}")

    document = fitz.open(pdf_path)

    parsed_output = {
        "file_name": pdf_path.name,
        "pages": []
    }

    print(f"Number of pages: {len(document)}")

    for page_number, page in enumerate(document, start=1):
        print(f"Reading page {page_number}")
        page_text = page.get_text("text")

        parsed_output["pages"].append({
            "page_number": page_number,
            "text": page_text
        })

    document.close()
    return parsed_output

def main() -> None:
    pdf_files = list(Path("data/raw").glob("*.pdf"))
    print("PDF files found:", pdf_files)

    if not pdf_files:
        raise FileNotFoundError("No PDF files found in data/raw.")

    pdf_path = pdf_files[0]
    parsed_data = extract_pdf_text(pdf_path)

    output_path = PARSED_DIR / f"{pdf_path.stem}_text.json"
    save_json(parsed_data, output_path)

    print(f"Parsed text saved to: {output_path}")

if __name__ == "__main__":
    main()