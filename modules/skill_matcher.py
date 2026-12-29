ROLE_SKILLS = {
    "Web Developer": [
        "HTML", "CSS", "JavaScript", "React",
        "Bootstrap", "Git", "REST API"
    ],

    "Software Developer": [
        "Python", "Java", "C", "C++",
        "Data Structures", "Algorithms", "OOP", "Git"
    ],

    "Python Developer": [
        "Python", "Flask", "Django",
        "SQL", "SQLite", "Git", "REST API"
    ],

    "Data Analyst": [
        "Python", "SQL", "Excel",
        "Power BI", "Pandas", "NumPy"
    ],

    "Machine Learning Engineer": [
        "Python", "Machine Learning",
        "Pandas", "NumPy", "SQL"
    ]
}


def match_skills(resume_skills, job_role):
    required_skills = ROLE_SKILLS.get(job_role, [])

    if not required_skills:
        return {
            "score": 0,
            "matched_skills": [],
            "missing_skills": [],
            "suggestions": ["Please select a supported job role."]
        }

    resume_skills_lower = {
        skill.lower() for skill in resume_skills
    }

    matched_skills = [
        skill for skill in required_skills
        if skill.lower() in resume_skills_lower
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill.lower() not in resume_skills_lower
    ]

    score = round(
        (len(matched_skills) / len(required_skills)) * 100,
        2
    )

    suggestions = [
        f"Learn and practice {skill}."
        for skill in missing_skills
    ]

    if not suggestions:
        suggestions.append(
            "You have all the listed skills for this role. Keep practicing."
        )

    return {
        "score": score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "suggestions": suggestions
    }