import time
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from studybuddy.chains import summarise_map_reduce, summarise_stuff
from studybuddy.loaders import load_all, load_web_page

all_docs = load_all("data")
txt_docs = [d for d in all_docs if d.metadata.get("file_type") == "txt"]
pdf_docs = [d for d in all_docs if d.metadata.get("file_type") == "pdf"]
web_docs = load_web_page("https://en.wikipedia.org/wiki/Large_language_model")

print(f"Loaded txt docs: {len(txt_docs)} | meta: {txt_docs[0].metadata if txt_docs else 'none'}")
print(f"Loaded pdf docs: {len(pdf_docs)} | meta: {pdf_docs[0].metadata if pdf_docs else 'none'}")
print(f"Loaded web docs: {len(web_docs)} | meta: {web_docs[0].metadata if web_docs else 'none'}")

web_text = " ".join(web_docs[0].page_content.split())
t0 = time.perf_counter()
stuff_summary = summarise_stuff(web_text, max_chars=8000)
stuff_time = time.perf_counter() - t0
print(f"\n=== STUFF SUMMARY (Web, {stuff_time:.2f}s) ===")
print(stuff_summary)

pdf_path = next(Path("data").glob("*.pdf"), None)
if pdf_path:
    pages = PyPDFLoader(str(pdf_path)).load()
    t0 = time.perf_counter()
    mr_summary = summarise_map_reduce(pages, max_pages=5)
    mr_time = time.perf_counter() - t0
    print(f"\n=== MAP-REDUCE SUMMARY ({pdf_path.name}, {mr_time:.2f}s) ===")
    print(mr_summary)
else:
    print("\nNo PDF found in data/ for map-reduce test.")
