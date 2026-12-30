from studybuddy.kb import build_index, get_retriever

store = build_index()
total = len(store.get()["ids"])
print(f"Chroma index ready at ./chroma_db | stored chunks: {total}\n")

questions = [
    "Why do we use map-reduce summarization instead of stuff?",
    "What problem does self-attention solve in the Transformer paper?",
    "How does positional encoding work in a Transformer?",
    "Why do LLMs need retrieved context or chat history?",
    "How are multi-head attention outputs combined?",
]

print("=== 5 Questions Check (k=2) ===")
for i, q in enumerate(questions, start=1):
    results = store.similarity_search(q, k=2)
    print(f"\nQ{i}: {q}")
    for rank, doc in enumerate(results, start=1):
        src = doc.metadata.get("source", "unknown")
        page = doc.metadata.get("page", "N/A")
        preview = " ".join(doc.page_content.split())[:110]
        print(f"  [{rank}] {src} | page {page} -> {preview}...")

probe = "How does the Transformer architecture use attention?"
print("\n=== k=2 vs k=6 (Similarity) ===")
for k_val in (2, 6):
    docs = get_retriever(k=k_val, search_type="similarity").invoke(probe)
    pages = [(d.metadata.get("source"), d.metadata.get("page")) for d in docs]
    print(f"k={k_val} -> {len(docs)} chunks | sources/pages: {pages}")

print("\n=== Similarity vs MMR (k=4) ===")
for mode in ("similarity", "mmr"):
    docs = get_retriever(k=4, search_type=mode).invoke(probe)
    print(f"\nMode: {mode}")
    for rank, d in enumerate(docs, start=1):
        src = d.metadata.get("source")
        page = d.metadata.get("page")
        snippet = " ".join(d.page_content.split())[:95]
        print(f"  [{rank}] {src} | page {page} -> {snippet}...")
