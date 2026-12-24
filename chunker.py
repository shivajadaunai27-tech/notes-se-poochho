from loader import load_pdf

def make_chunks(pages, size=500, overlap=100):
    chunks = []
    for p in pages:
        text = " ".join(p["text"].split())  # extra spaces hatao
        start = 0
        while start < len(text):
            chunks.append({"page": p["page"], "text": text[start:start + size]})
            if start + size >= len(text):
                break
            start += size - overlap
    return chunks

if __name__ == "__main__":
    chunks = make_chunks(load_pdf("notes.pdf"))
    print("Total chunks:", len(chunks))
    for c in chunks[:5]:
        print(c["page"], "->", c["text"])