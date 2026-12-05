import pymupdf 
from pathlib import Path 

# run with python src/ingest.py using venv inside RAG/ 
# or this from project root python RAG/src/ingest.py 

# PDF_DIRECTORY = Path("../docs/pdf") # works from RAG directory 

PROJECT_ROOT = Path(__file__).resolve().parents[2]

PDF_DIRECTORY = PROJECT_ROOT / "docs" / "pdf"

def extract_pdf(pdf_path: Path) -> list[dict]: 
    """ Extract text from a PDF, preserving page numbers."""

    pages = []

    document = pymupdf.open(pdf_path) 

    for page_number, page in enumerate(document.pages(), start=1): 
        text = page.get_text() 

        pages.append({
            "source": pdf_path.name, 
            "page": page_number, 
            "text": text 
        })

    document.close() 

    return pages 

def main(): 
    pdf_files = list(PDF_DIRECTORY.glob("*.pdf"))
    print(f"Found {len(pdf_files)} PDF files.")

    for pdf_path in pdf_files: 
        pages = extract_pdf(pdf_path)

        total_pages = len(pages) 
        pages_with_text = sum(
            bool(page["text"].strip())
            for page in pages 
        )

        print(f"\nDocument: {pdf_path.name}")
        print(f"Total pages: {total_pages}") 
        print(f"Pages containing text: {pages_with_text}")

        if pages: 
            print("\nFirst page preview:")
            print(pages[0]["text"][:500])

    # debugging: 
    print("Current working directory:")
    print(Path.cwd())

    print("\nScript location:")
    print(Path(__file__).resolve())

    print("\nPDF directory:")
    print(PDF_DIRECTORY.resolve())

    print("\nDoes PDF directory exist?")
    print(PDF_DIRECTORY.exists())
    # /debugging 

if __name__ == "__main__": 
    main() 

