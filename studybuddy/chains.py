from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet

llm = get_llm()

# DAY 4: Explain Chain
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert AI and Machine Learning teacher. "
        "Explain the topic for a {level} learner in under 120 words."
    ),
    ("human", "Explain {topic} in the AI context.")
])

explain_chain = explain_prompt | llm | StrOutputParser()


# DAY 4: Study Chain
revision_prompt = ChatPromptTemplate.from_template(
    "Convert this explanation into exactly 3 short revision points:\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | revision_prompt
    | llm
    | StrOutputParser()
)


# DAY 5: Generate Flashcards
def make_flashcards(topic):
    card_maker = llm.with_structured_output(FlashcardSet)

    result = card_maker.invoke(
        f"Create exactly 5 beginner-friendly flashcards about {topic}."
    )

    return result


# DAY 5: Generate Quiz
def make_quiz(topic):
    quiz_maker = llm.with_structured_output(QuizSet)

    result = quiz_maker.invoke(
        f"""
        Create exactly 3 beginner-friendly multiple-choice questions
        about {topic}.

        Each question must have exactly 4 options.
        correct_index must be between 0 and 3.
        Make sure the indexed option is actually correct.
        """
    )

    return result


# Run StudyBuddy
if __name__ == "__main__":

    topic = "LLM Basics"

    print("\n===== DAY 5: FLASHCARDS =====")

    flashcards = make_flashcards(topic)

    for card in flashcards.cards:
        print("\nQ:", card.question)
        print("A:", card.answer)

    print("\n===== DAY 5: TERMINAL QUIZ =====")

    quiz = make_quiz(topic)
    score = 0

    for number, question in enumerate(quiz.questions, start=1):

        print(f"\nQuestion {number}: {question.question}")

        for index, option in enumerate(question.options):
            print(f"{index}. {option}")

        while True:
            try:
                answer = int(input("Enter option (0-3): "))
                if 0 <= answer <= 3:
                    break
                print("Please enter a number between 0 and 3.")
            except ValueError:
                print("Please enter a valid number.")

        if answer == question.correct_index:
            print("Correct!")
            score += 1
        else:
            print(
                "Incorrect! Correct answer:",
                question.options[question.correct_index]
            )

    print("\n===== QUIZ RESULT =====")
    print(f"Your Score: {score}/3")