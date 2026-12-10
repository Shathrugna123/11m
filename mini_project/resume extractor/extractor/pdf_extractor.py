import fitz  # PyMuPDF

def extract_text_from_pdf(pdf_path):
    docs = fitz.open(pdf_path)

    for page in docs:
        text = page.get_text()
        print(text)

    docs.close()