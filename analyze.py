from .extract import extract_text_from_pdf
from .clean import clean_text

def analyze_resume(resume_path, job_description):
    # Extract and clean text
    resume_raw = extract_text_from_pdf(resume_path)
    resume_clean = clean_text(resume_raw)
    jd_clean = clean_text(job_description)

    # Example skill lists (you can expand this)
    skills_list = ['python', 'java', 'sql', 'aws', 'git', 'machine learning', 'data analysis', 'rest api', 'html', 'css']

    resume_skills = [skill for skill in skills_list if skill in resume_clean]
    jd_skills = [skill for skill in skills_list if skill in jd_clean]

    matched_skills = [skill for skill in resume_skills if skill in jd_skills]
    missing_skills = [skill for skill in jd_skills if skill not in matched_skills]

    similarity_score = len(matched_skills) / len(jd_skills) if jd_skills else 0

    return {
        'resume_skills': resume_skills,
        'jd_skills': jd_skills,
        'matched_skills': matched_skills,
        'missing_skills': missing_skills,
        'similarity_score': similarity_score
    }
