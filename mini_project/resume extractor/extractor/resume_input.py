
from pathlib import Path

def get_resume_path():

    file_path = input("Enter the path of the resume file: ").strip().strip('"')

    file = Path(file_path)

    if not file.exists():
        raise FileNotFoundError("The specified file does not exist.")

    if file.suffix.lower() not in [".pdf", ".docx", ".txt"]:
        raise ValueError("Unsupported file format.")

    print(f"File '{file.name}' is valid and ready for processing.")

    return file
