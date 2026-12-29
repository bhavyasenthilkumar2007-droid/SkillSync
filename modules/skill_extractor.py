import re


SKILLS = [
    "Python",
    "Java",
    "C++",
    "C",
    "HTML",
    "CSS",
    "JavaScript",
    "React",
    "Flask",
    "Django",
    "SQL",
    "MySQL",
    "SQLite",
    "Git",
    "REST API",
    "Excel",
    "Power BI",
    "Pandas",
    "NumPy",
    "Machine Learning",
    "Data Structures",
    "Algorithms",
    "OOP",
    "Node.js",
    "Bootstrap",
]


def extract_skills(text):
    if not text:
        return []

    found_skills = []
    text_lower = text.lower()

    for skill in SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(skill.lower()) + r"(?![a-z0-9])"

        if re.search(pattern, text_lower):
            found_skills.append(skill)

    return found_skills