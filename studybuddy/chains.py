from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet

_explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You explain concepts clearly to a {level} learner in under 120 words. "
        "Keep definitions accurate and concise.",
    ),
    ("human", "Explain {topic}."),
])

_points_prompt = ChatPromptTemplate.from_template(
    "Turn the following explanation into exactly 3 short, high-signal revision bullet points:\n\n{text}"
)

_summarise_prompt = ChatPromptTemplate.from_template(
    "Summarise the following study material for a beginner in 5 concise bullet points. "
    "Stick strictly to the provided text:\n\n{text}"
)

def build_explain_chain(
    provider: str | None = None,
    model: str | None = None,
    temperature: float = 0.3,
):
    llm = get_llm(provider=provider, model=model, temperature=temperature)
    return _explain_prompt | llm | StrOutputParser()

def build_study_chain(
    provider: str | None = None,
    model: str | None = None,
    temperature: float = 0.3,
):
    explain_chain = build_explain_chain(
        provider=provider,
        model=model,
        temperature=temperature,
    )
    points_llm = get_llm(provider=provider, model=model, temperature=temperature)
    points_chain = _points_prompt | points_llm | StrOutputParser()
    return explain_chain | (lambda text: {"text": text}) | points_chain

def build_summarise_chain(
    provider: str | None = None,
    model: str | None = None,
    temperature: float = 0.2,
):
    llm = get_llm(provider=provider, model=model, temperature=temperature)
    return _summarise_prompt | llm | StrOutputParser()

explain_chain = build_explain_chain()
study_chain = build_study_chain()
summarise_chain = build_summarise_chain()

def make_flashcards(
    topic: str,
    count: int = 5,
    provider: str | None = None,
    model: str | None = None,
) -> FlashcardSet:
    llm = get_llm(provider=provider, model=model, temperature=0.2)
    structured_llm = llm.with_structured_output(FlashcardSet)
    return structured_llm.invoke(
        f"Create {count} beginner-friendly flashcards about {topic}."
    )

def make_quiz(
    topic: str,
    count: int = 3,
    provider: str | None = None,
    model: str | None = None,
) -> QuizSet:
    llm = get_llm(provider=provider, model=model, temperature=0.2)
    structured_llm = llm.with_structured_output(QuizSet)
    quiz = structured_llm.invoke(
        f"Create {count} multiple-choice quiz questions about {topic}. "
        "Each question must have exactly 4 options and answer_index between 0 and 3."
    )
    for idx, q in enumerate(quiz.questions, start=1):
        if len(q.options) != 4:
            raise ValueError(f"Question {idx} does not have exactly 4 options.")
        if not (0 <= q.answer_index <= 3):
            raise ValueError(f"Question {idx} has invalid answer_index: {q.answer_index}")
    return quiz

def summarise_stuff(
    text: str,
    provider: str | None = None,
    model: str | None = None,
    max_chars: int = 8000,
) -> str:
    chain = build_summarise_chain(provider=provider, model=model, temperature=0.2)
    return chain.invoke({"text": text[:max_chars]})

def summarise_map_reduce(
    docs: list[Document],
    provider: str | None = None,
    model: str | None = None,
    max_pages: int = 6,
) -> str:
    chain = build_summarise_chain(provider=provider, model=model, temperature=0.2)
    pages = docs[:max_pages]
    inputs = [{"text": p.page_content[:4000]} for p in pages if p.page_content.strip()]
    if not inputs:
        return "No readable text found in documents."
    part_summaries = chain.batch(inputs)
    combined = "\n\n".join(part_summaries)
    return chain.invoke({"text": combined[:8000]})
