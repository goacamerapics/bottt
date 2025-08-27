from typing import List
from pypdf import PdfReader
from io import BytesIO


def extract_text_from_pdf(content: bytes) -> List[str]:
    reader = PdfReader(BytesIO(content))
    pages = []
    for page in reader.pages:
        text = page.extract_text() or ""
        pages.append(text.strip())
    return pages
