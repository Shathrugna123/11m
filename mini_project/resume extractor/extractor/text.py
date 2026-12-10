from extractor.pdf_extractor import extract_text_from_pdf
from extractor.docx_extractor import extract_text_from_docx

def preprocess_text(text):
    text = text.strip()
    line = text.splitlines()
    clean_lines = []

    for line in line:
        clean_line = " ".join(line.split())
        if clean_line:
            clean_lines.append(clean_line)

    return "\n".join(clean_lines)


