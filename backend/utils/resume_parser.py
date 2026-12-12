from pathlib import Path
from pypdf import PdfReader
from docx import Document

def extract_text_from_pdf(file_path: str) -> str:
    """Extract text from a PDF resume."""

    reader = PdfReader(file_path)

    extracted_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            extracted_text += text + "\n"

    return extracted_text.strip()

def extract_text_from_docx(file_path: str) -> str:
    """Extract text from a DOCX resume."""

    document = Document(file_path)

    extracted_text = ""

    for paragraph in document.paragraphs:
        if paragraph.text:
            extracted_text += paragraph.text + "\n"

    return extracted_text.strip()

def extract_resume_text(file_path: str) -> str:
    """Extract resume text based on file extension."""

    file = Path(file_path)

    if not file.exists():
        raise FileNotFoundError(f"Resume file not found: {file_path}")

    extension = file.suffix.lower()

    if extension == ".pdf":
        return extract_text_from_pdf(file_path)

    elif extension == ".docx":
        return extract_text_from_docx(file_path)

    else:
        raise ValueError("Unsupported file format. Please upload PDF or DOCX.")