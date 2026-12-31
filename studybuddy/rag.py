from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from studybuddy.kb import get_retriever
from studybuddy.llm import get_llm

RAG_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        "Answer the question ONLY using the context below. "
        "If the context does not contain the answer, respond exactly with: "
        "\"I don't know from these notes.\"\n"
        "When you answer, end with a short 'Sources:' line listing the exact "
        "file name and page number you used (e.g., [data/attention_paper.pdf p.2]).\n\n"
        "Context:\n{context}",
    ),
    ("human", "{question}"),
])

def format_docs(docs: list[Document]) -> str:
    return "\n\n".join(
        f"[{d.metadata.get('source', 'unknown')} p.{d.metadata.get('page', '-')}]\n{d.page_content}"
        for d in docs
    )

def build_rag_chain(
    k: int = 4,
    search_type: str = "similarity",
    provider: str | None = None,
    model: str | None = None,
):
    retriever = get_retriever(k=k, search_type=search_type)
    llm = get_llm(provider=provider, model=model, temperature=0.0)
    return (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | RAG_PROMPT
        | llm
        | StrOutputParser()
    )

def ask_notes(
    question: str,
    k: int = 4,
    search_type: str = "similarity",
    provider: str | None = None,
    model: str | None = None,
) -> tuple[str, list[Document]]:
    retriever = get_retriever(k=k, search_type=search_type)
    docs = retriever.invoke(question)
    context = format_docs(docs)
    llm = get_llm(provider=provider, model=model, temperature=0.0)
    answer = (RAG_PROMPT | llm | StrOutputParser()).invoke(
        {"context": context, "question": question}
    )
    return answer, docs

rag_chain = build_rag_chain()
