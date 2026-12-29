import numpy as np
from studybuddy.kb import get_embeddings, split_docs
from studybuddy.loaders import load_all

docs = load_all("data")
print(f"Loaded {len(docs)} documents from data/\n")

print("=== Chunk Size Comparison ===")
print("| Chunk Size | Overlap | Total Chunks | Sample Boundary Check |")
print("| ---: | ---: | ---: | --- |")
for size in (300, 1000, 2000):
    overlap = max(50, size // 5)
    chunks = split_docs(docs, chunk_size=size, chunk_overlap=overlap)
    sample_end = chunks[0].page_content[-35:].replace("\n", " ") if chunks else ""
    cut_flag = "clean" if sample_end.endswith((".", "!", "?", ";")) else "mid-sentence"
    print(f"| {size} | {overlap} | {len(chunks)} | {cut_flag} (`...{sample_end}`) |")

sentences = [
    "S1: RAG retrieves relevant document chunks before generating an answer.",
    "S2: Vector embeddings map text with similar meaning to nearby numbers.",
    "S3: AI agents use tools and memory to plan steps toward a goal.",
    "S4: Filter coffee tastes best with freshly ground chicory beans.",
    "S5: The monsoon rain delayed the evening suburban train in Chennai.",
    "S6: Remember to file your annual income tax return before July.",
]

print("\nLoading local embedding model...")
emb = get_embeddings()
vectors = np.array(emb.embed_documents([s.split(": ", 1)[1] for s in sentences]))

def cosine(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

print("\n=== 6x6 Cosine Similarity Matrix ===")
header = "| Pair | " + " | ".join(f"S{i}" for i in range(1, 7)) + " |"
sep = "| --- | " + " | ".join("---:" for _ in range(6)) + " |"
print(header)
print(sep)
for i in range(6):
    row = " | ".join(f"{cosine(vectors[i], vectors[j]):.3f}" for j in range(6))
    print(f"| **S{i+1}** | {row} |")

print("\nSentences:")
for s in sentences:
    print(" ", s)
