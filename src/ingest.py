import pymupdf
from src.models import Page


def extract_pages(pdf_path: str) -> list[Page]:
    doc = pymupdf.open(pdf_path)
    pages: list[Page] = []
    for page_num, page in enumerate(doc, start=1):
        text = page.get_text('text').strip()
        if text:
            pages.append(Page(page=page_num, text=text))
    return pages

