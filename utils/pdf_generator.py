from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf_report(
    filename,
    ats_score,
    semantic_score,
    matched_skills,
    missing_skills,
    ai_analysis,
    suggestions
):

    pdf = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph("AI Resume Analysis Report", styles["Title"])
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(f"ATS Score: {ats_score}%", styles["BodyText"])
    )

    content.append(
        Paragraph(
            f"Semantic Score: {semantic_score}%",
            styles["BodyText"]
        )
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            "Matched Skills: " +
            ", ".join(matched_skills),
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            "Missing Skills: " +
            ", ".join(missing_skills),
            styles["BodyText"]
        )
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph("AI Analysis", styles["Heading2"])
    )

    content.append(
        Paragraph(ai_analysis, styles["BodyText"])
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            "Resume Improvement Suggestions",
            styles["Heading2"]
        )
    )
    ai_analysis = ai_analysis.replace("**", "")

    suggestions = suggestions.replace("**", "")
    content.append(
        Paragraph(
            suggestions,
            styles["BodyText"]
        )
    )

    pdf.build(content)