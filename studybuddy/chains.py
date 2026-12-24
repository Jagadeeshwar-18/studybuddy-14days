from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from studybuddy.llm import get_llm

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
