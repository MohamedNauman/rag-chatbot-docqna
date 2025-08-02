from PyPDF2 import PdfReader
from pptx import Presentation
from docx import Document
def extract_text_from_pdf(path):
    reader=PdfReader(path)
    return "\n".join([page.extract_text() or "" for page in reader.pages])

def extract_text_from_pptx(path):
    prs=Presentation(path)
    return "\n".join(shape.text for slide in prs.slides for shape in slide.shapes if hasattr(shape, "text"))

def extract_text_from_docx(path):
    doc=Document(path)
    return "\n".join([para.text for para in doc.paragraphs])

def extract_text(file_path,ext):
    if ext=="pdf":
        return extract_text_from_pdf(file_path)
    elif ext=="pptx":
        return extract_text_from_pptx(file_path)
    elif ext=="docx":
        return extract_text_from_docx(file_path)
    else:
        return ""
