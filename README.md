# SkillSync – Resume and Job Skill Analyzer

## About the Project

SkillSync is a web-based Resume and Job Skill Analyzer developed using Python and Flask. It helps users analyze their resumes based on selected job roles, identify matching and missing skills, and understand which skills they should improve.

## Features

- User Registration and Login
- Secure Password Hashing
- Resume Upload (PDF format)
- Automatic Skill Extraction
- Job Role-Based Skill Matching
- Skill Match Percentage
- Matched and Missing Skills Display
- Personalized Learning Suggestions
- PDF Analysis Report Download
- Analysis History
- User Profile

## Technologies Used

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Flask
- **Database:** SQLite
- **PDF Processing:** PyPDF2
- **PDF Report Generation:** ReportLab

## Supported Job Roles

1. Web Developer
2. Software Developer
3. Python Developer
4. Data Analyst
5. Machine Learning Engineer

## Project Structure

```text
SkillSync/
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── database/
├── modules/
├── templates/
├── static/
├── uploads/
├── reports/
└── tests/
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd SkillSync
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

5. Open your browser:

```text
http://127.0.0.1:5000
```

## How It Works

1. Create an account and log in.
2. Select a target job role.
3. Upload a PDF resume.
4. SkillSync extracts skills from the resume.
5. The system compares extracted skills with predefined job-role requirements.
6. View the skill match score and missing skills.
7. Download the analysis report as a PDF.

## Important Note

The current version uses predefined skill lists and rule-based matching. The match percentage is an estimate based on the skills configured for each job role. It is not an official ATS score or an AI-based recruitment decision.

## Future Enhancements

- AI-based resume analysis
- More job roles and skill categories
- Persistent profile editing
- Improved resume recommendations
- Online deployment

## Developed By

**Bhavya S**

B.Tech – Information Technology
