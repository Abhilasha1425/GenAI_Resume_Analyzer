from utils.skill_extractor import extract_skills


def calculate_skill_match(resume_text, jd_text):

    # Extract skills
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)

    # Convert to lowercase sets
    resume_skills_set = set(
        [skill.lower() for skill in resume_skills]
    )

    jd_skills_set = set(
        [skill.lower() for skill in jd_skills]
    )

    # Find matching skills
    matched_skills = resume_skills_set.intersection(
        jd_skills_set
    )

    # Find missing skills
    missing_skills = jd_skills_set - resume_skills_set

    # Calculate ATS score
    if len(jd_skills_set) > 0:

        ats_score = (
            len(matched_skills) / len(jd_skills_set)
        ) * 100

    else:

        ats_score = 0

    return {
        "resume_skills": resume_skills,
        "jd_skills": jd_skills,
        "matched_skills": list(matched_skills),
        "missing_skills": list(missing_skills),
        "ats_score": round(ats_score, 2)
    }