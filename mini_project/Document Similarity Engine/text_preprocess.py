from get_docment import extract_text_from_pdf

def preprocess_text(text):
    text = text.strip()
    line = text.splitlines()
    clean_lines = []

    for line in line:
        clean_line = " ".join(line.split())
        if clean_line:
            clean_lines.append(clean_line)

    return " ".join(clean_lines)