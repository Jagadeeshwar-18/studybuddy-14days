from pydantic import BaseModel, Field

class Flashcard(BaseModel):
    question: str = Field(description="A short, clear study question")
    answer: str = Field(description="A concise one-line answer")

class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard] = Field(min_length=1)

class QuizQuestion(BaseModel):
    question: str = Field(description="A multiple-choice study question")
    options: list[str] = Field(min_length=4, max_length=4, description="Exactly 4 answer choices")
    answer_index: int = Field(ge=0, le=3, description="Index (0-3) of the correct option")
    explanation: str = Field(description="Brief reason why the option is correct")

class QuizSet(BaseModel):
    topic: str
    questions: list[QuizQuestion] = Field(min_length=1)
