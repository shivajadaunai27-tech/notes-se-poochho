import os
import requests
from loader import load_pdf
from chunker import make_chunks
from search import build_index, search

def answer(question, found):
    context = "\n".join(f"[Page {c['page']}] {c['text']}" for c in found)
    prompt = ("Answer from the notes below and mention page numbers. "
              "If the answer is not in the notes, start with "
              "'Notes mein nahi mila. General knowledge se:' and then answer, "
              "without page numbers. Write in normal sentence case.\n\n"
              f"Notes:\n{context}\n\nQuestion: {question}")
    r = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {os.environ['GROQ_API_KEY']}"},
        json={"model": "openai/gpt-oss-120b",
              "messages": [{"role": "user", "content": prompt}]},
        timeout=60)
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]

if __name__ == "__main__":
    chunks = make_chunks(load_pdf("notes.pdf"))
    index = build_index(chunks)
    while True:
        q = input("\nSawaal (band karne ke liye q): ")
        if q == "q":
            break
        print(answer(q, search(q, index, chunks)))