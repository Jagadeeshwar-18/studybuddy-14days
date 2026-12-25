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

explain_chain = build_explain_chain()
study_chain = build_study_chain()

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
