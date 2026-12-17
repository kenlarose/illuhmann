import pymupdf


def extract_pages(pdf_path: str) -> list[dict]:
    doc = pymupdf.open(pdf_path)
    pages = []
    for page_num, page in enumerate(doc, start=1):
        text = page.get_text('text').strip()
        if text:
            pages.append({'page': page_num, 'text': text})
    return pages


if __name__ == '__main__':
    pages = extract_pages('data/attention-is-all-you-need.pdf')
    print(f"Extracted {len(pages)} pages.")
    print(f"Page 1 preview:\n{pages[0]['text'][:300]}...")
