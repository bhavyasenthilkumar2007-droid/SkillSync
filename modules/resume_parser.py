from PyPDF2 import PdfReader


def extract_resume_text(file_path):
    try:
        reader = PdfReader(file_path)

        text_parts = []

        for page in reader.pages:
            text_parts.append(page.extract_text() or "")

        return "\n".join(text_parts).strip()

    except Exception as error:
        raise ValueError(f"Unable to read this PDF: {error}")