def extract_skills(resume_text):

    skills_database = [

        "Python",
        "SQL",
        "Machine Learning",
        "Deep Learning",
        "Data Science",
        "Data Analysis",
        "Power BI",
        "Tableau",
        "Excel",
        "Pandas",
        "NumPy",
        "Matplotlib",
        "Seaborn",
        "TensorFlow",
        "PyTorch",
        "MongoDB",
        "Git",
        "GitHub",
        "Cloud Computing",
        "Statistics",
        "EDA",
        "NLP",
        "Artificial Intelligence",
        "Business Intelligence",
        "Scikit-learn",
        "KNN",
        "SVM",
        "Random Forest",
        "Regression",
        "Classification"
    ]

    detected_skills = []

    resume_text_lower = resume_text.lower()

    for skill in skills_database:

        if skill.lower() in resume_text_lower:

            detected_skills.append(skill)

    return detected_skills