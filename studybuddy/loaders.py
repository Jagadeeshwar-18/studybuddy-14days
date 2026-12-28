from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader
from langchain_core.documents import Document

def load_all(folder: str | Path = "data") -> list[Document]:
    root = Path(folder)
    if not root.exists():
        return []

    docs: list[Document] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        suffix = path.suffix.lower()
        if suffix == ".pdf":
            loaded = PyPDFLoader(str(path)).load()
            for doc in loaded:
                doc.metadata.setdefault("source", str(path))
                doc.metadata["file_type"] = "pdf"
            docs.extend(loaded)
        elif suffix in {".txt", ".md"}:
            loaded = TextLoader(str(path), encoding="utf-8").load()
            for doc in loaded:
                doc.metadata.setdefault("source", str(path))
                doc.metadata["file_type"] = suffix.lstrip(".")
            docs.extend(loaded)
    return docs

def load_web_page(url: str) -> list[Document]:
    docs = WebBaseLoader(url).load()
    for doc in docs:
        doc.metadata.setdefault("source", url)
        doc.metadata["file_type"] = "web"
    return docs
