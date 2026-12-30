import os
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from studybuddy.loaders import load_all

DEFAULT_CHUNK_SIZE = 1000
DEFAULT_CHUNK_OVERLAP = 200
DEFAULT_EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
DEFAULT_PERSIST_DIR = "./chroma_db"
DEFAULT_COLLECTION = "studybuddy"

def split_docs(
    docs: list[Document],
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    chunk_overlap: int = DEFAULT_CHUNK_OVERLAP,
) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )
    return splitter.split_documents(docs)

def get_embeddings(model_name: str | None = None) -> HuggingFaceEmbeddings:
    resolved = model_name or os.getenv("EMBEDDING_MODEL", DEFAULT_EMBEDDING_MODEL)
    return HuggingFaceEmbeddings(model_name=resolved)

def build_index(
    data_folder: str = "data",
    persist_directory: str = DEFAULT_PERSIST_DIR,
    collection_name: str = DEFAULT_COLLECTION,
) -> Chroma:
    store = Chroma(
        collection_name=collection_name,
        embedding_function=get_embeddings(),
        persist_directory=persist_directory,
    )
    if not store.get(limit=1)["ids"]:
        docs = load_all(data_folder)
        if docs:
            store.add_documents(split_docs(docs))
    return store

def get_retriever(
    k: int = 4,
    search_type: str = "similarity",
    persist_directory: str = DEFAULT_PERSIST_DIR,
    collection_name: str = DEFAULT_COLLECTION,
):
    store = build_index(
        persist_directory=persist_directory,
        collection_name=collection_name,
    )
    return store.as_retriever(search_type=search_type, search_kwargs={"k": k})
