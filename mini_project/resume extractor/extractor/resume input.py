from pathlib import Path
file_path = input("Enter the path of the resume file: ")

file = Path(file_path)

if not file.exists():
    print("The specified file does not exist.")
elif file.suffix.lower() not in ['.pdf', '.docx', '.txt']:
    print("Unsupported file format. Please provide a PDF, DOCX, or TXT file.")
else:
    print(f"File '{file.name}' is valid and ready for processing.")