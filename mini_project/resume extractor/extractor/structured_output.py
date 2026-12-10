
import json

from extractor.resume_input import get_resume_path
from extractor.pdf_extractor import extract_text_from_pdf
from extractor.docx_extractor import extract_text_from_docx
from extractor.text import preprocess_text

from extractor.candidate_extractor import extract_candidate_info
from extractor.skill_extractor import extract_skills
from extractor.education_extractor import extract_education
from extractor.experience_extractor import extract_experience
from extractor.project_extractor import extract_projects


def create_resume_output(text):

    resume_data = {
        "candidate": extract_candidate_info(text),
        "skills": extract_skills(text),
        "education": extract_education(text),
        "experience": extract_experience(text),
        "projects": extract_projects(text)
    }

    return resume_data


if __name__ == "__main__":

    file_path = get_resume_path()

    if file_path.suffix.lower() == ".pdf":
        raw_text = extract_text_from_pdf(file_path)

    elif file_path.suffix.lower() == ".docx":
        raw_text = extract_text_from_docx(file_path)

    else:
        raise ValueError("TXT extraction is not implemented yet.")

    clean_text = preprocess_text(raw_text)

    result = create_resume_output(clean_text)

    print("\n========== RESUME ANALYSIS ==========\n")

    print(json.dumps(result, indent=4))
