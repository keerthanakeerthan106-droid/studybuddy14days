# Day 05 – Structured Output: Flashcards and Quizzes

## What I Learned
- Why structured output is useful compared to free-text responses.
- Pydantic models and Field descriptions.
- Using LangChain's `with_structured_output()`.
- Validating generated data with Pydantic.
- Generating flashcards and multiple-choice quizzes.

## What I Built
- Created `studybuddy/schemas.py` with Flashcard and Quiz Pydantic models.
- Added `make_flashcards(topic)` to generate 5 flashcards.
- Added `make_quiz(topic)` to generate 3 multiple-choice questions.
- Built an interactive terminal quiz that accepts answers and calculates the score.

## Testing
- Successfully generated 5 flashcards.
- Successfully generated 3 quiz questions.
- Verified that each question has 4 options and the correct answer index is within the valid range.
- Ran the terminal quiz and calculated the score.

## Learning Observation
The AI generated some ambiguous questions and incorrect answer keys. This helped me understand that structured output validation checks the data format, but does not guarantee factual correctness.

## Technologies Used
Python, LangChain, Pydantic, Groq