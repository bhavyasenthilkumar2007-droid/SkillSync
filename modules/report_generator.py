import os
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_report(report_path, user_name, job_role,
                    score, matched_skills,
                    missing_skills, suggestions):

    os.makedirs(os.path.dirname(report_path), exist_ok=True)

    document = SimpleDocTemplate(
        report_path,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.HexColor("#243b80"),
        fontSize=24,
        spaceAfter=20
    )

    story = []

    story.append(Paragraph("SkillSync", title_style))
    story.append(Paragraph(
        "Resume and Job Skill Analysis Report",
        styles["Heading2"]
    ))
    story.append(Spacer(1, 15))

    story.append(Paragraph(
        f"<b>Candidate:</b> {user_name}",
        styles["Normal"]
    ))
    story.append(Paragraph(
        f"<b>Target Role:</b> {job_role}",
        styles["Normal"]
    ))
    story.append(Paragraph(
        f"<b>Skill Match Score:</b> {score}%",
        styles["Normal"]
    ))

    story.append(Spacer(1, 20))
    story.append(Paragraph("Matched Skills", styles["Heading2"]))

    matched_text = ", ".join(matched_skills) or "None found"
    story.append(Paragraph(matched_text, styles["Normal"]))

    story.append(Spacer(1, 15))
    story.append(Paragraph("Missing Skills", styles["Heading2"]))

    missing_text = ", ".join(missing_skills) or "None"
    story.append(Paragraph(missing_text, styles["Normal"]))

    story.append(Spacer(1, 15))
    story.append(Paragraph("Learning Suggestions", styles["Heading2"]))

    for suggestion in suggestions:
        story.append(Paragraph(
            f"- {suggestion}",
            styles["Normal"]
        ))
        story.append(Spacer(1, 5))

    story.append(Spacer(1, 20))

    note = (
        "Note: This score is based on SkillSync's predefined "
        "role-based skill list. It is not an official ATS score."
    )

    story.append(Paragraph(note, styles["Italic"]))

    document.build(story)

    return report_path