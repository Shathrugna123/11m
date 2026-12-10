
import json

from candidate_extractor import extract_candidate_info
from skill_extractor import extract_skills
from education_extractor import extract_education
from experience_extractor import extract_experience
from project_extractor import extract_projects


def create_resume_output(text):

    resume_data = {
        "candidate": extract_candidate_info(text),
        "skills": extract_skills(text),
        "education": extract_education(text),
        "experience": extract_experience(text),
        "projects": extract_projects(text)
    }

    return resume_data


# Sample resume
resume_text = """
Dhiru
Email: dhiru@gmail.com
Location: Bangalore

EDUCATION
B.Tech in Computer Science
REVA University
2023 - 2027
CGPA: 8.2

SKILLS
Python, Django, MySQL, Machine Learning

WORK EXPERIENCE
Python Developer
ABC Technologies
Jan 2025 - Dec 2025
Developed REST APIs using Django.

PROJECTS
JobFit AI
An intelligent recruitment platform.
Technologies: Python, Django, spaCy
GitHub: github.com/example/jobfit
"""

result = create_resume_output(resume_text)

print(json.dumps(result, indent=4))
