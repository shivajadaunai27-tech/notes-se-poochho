import os, time
import numpy as np
import requests
from loader import load_pdf
from chunker import make_chunks

MODEL = "models/gemini-embedding-001"
URL = f"https://generativelanguage.googleapis.com/v1beta/{MODEL}:batchEmbedContents"

def embed(texts):
    vectors = []
    for i in range(0, len(texts), 50):
        body = {"requests": [{"model": MODEL, "content": {"parts": [{"text": t}]}}
                             for t in texts[i:i + 50]]}
        headers = {"x-goog-api-key": os.environ["GEMINI_API_KEY"]}
        for attempt in range(4):
            r = requests.post(URL, json=body, headers=headers, timeout=60)
            if r.status_code != 429:
                break
            print("Free limit, 60 sec ruk rahe hain...")
            time.sleep(60)
        r.raise_for_status()
        vectors += [e["values"] for e in r.json()["embeddings"]]
    v = np.array(vectors)
    return v / np.linalg.norm(v, axis=1, keepdims=True)

def build_index(chunks):
    if os.path.exists("index.npy"):
        saved = np.load("index.npy")
        if len(saved) == len(chunks):
            return saved
    index = embed([c["text"] for c in chunks])
    np.save("index.npy", index)
    return index

def search(question, index, chunks, k=4):
    scores = index @ embed([question])[0]
    return [chunks[i] for i in np.argsort(scores)[::-1][:k]]

if __name__ == "__main__":
    chunks = make_chunks(load_pdf("notes.pdf"))
    index = build_index(chunks)
    question = input("Sawaal: ")
    for c in search(question, index, chunks):
        print("\nPage", c["page"], ":", c["text"][:200])