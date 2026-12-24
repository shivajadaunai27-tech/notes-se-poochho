from pypdf import PdfReader

def load_pdf(path):
    reader = PdfReader(path)
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        if text.strip():
            pages.append({"page": number, "text": text})
    return pages

if __name__ == "__main__":
    pages = load_pdf("notes.pdf")
    print("Pages with text:", len(pages))
    if pages:
        print(pages[0]["text"][:500])