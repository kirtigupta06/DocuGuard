import pymupdf
def extract_text(pdf_path):
    with pymupdf.open(pdf_path) as doc:
        text=""
        pages_text=[]
        for i in range(doc.page_count):
            page=doc[i]
            pages_text.append(page.get_text())
        text="\n".join(pages_text)
        return text