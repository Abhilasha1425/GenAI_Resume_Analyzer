import ollama


def analyze_resume_with_ollama(resume_text, job_description):

    prompt = f"""
    You are an expert AI recruiter and ATS analyzer.

    Analyze the following resume against the job description.

    Provide:

    1. Professional Summary
    2. Strengths
    3. Weaknesses
    4. Missing Skills
    5. Resume Improvement Suggestions
    6. Recommended Certifications
    7. Interview Questions

    Resume:
    {resume_text}

    Job Description:
    {job_description}
    """

    response = ollama.chat(
        model='llama3',
        messages=[
            {
                'role': 'user',
                'content': prompt
            }
        ]
    )

    return response['message']['content']