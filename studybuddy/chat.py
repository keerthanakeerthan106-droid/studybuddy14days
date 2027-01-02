
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

llm = get_llm()

# StudyBuddy persona
SYSTEM_MESSAGE = SystemMessage(
    content="""
    You are StudyBuddy, a friendly study assistant for beginners.

    - Be patient, supportive, and encouraging.
    - Explain concepts in simple language.
    - Help learners understand instead of just giving answers.
    - Ask one check-your-understanding question at the end
      of explanations.
    - If you do not know something, say so honestly.
    """
)

# False = Full conversation history
# True = Keep system message + last four messages
ENABLE_TRIMMING = False


def chat(history, user_text):

    # Copy existing conversation history
    updated_history = list(history)

    # Add system message only if missing
    if not updated_history:
        updated_history = [SYSTEM_MESSAGE]

    # Add user's message
    updated_history.append(HumanMessage(content=user_text))

    # Send conversation history to LLM
    reply = llm.invoke(updated_history)

    # Store AI response in history
    updated_history.append(reply)

    # Trim conversation history if enabled
    if ENABLE_TRIMMING:
        updated_history = (
            [updated_history[0]] + updated_history[-4:]
        )

    return reply.content, updated_history


# Main terminal chat application
if __name__ == "__main__":

    # Start with exactly one system message
    history = [SYSTEM_MESSAGE]

    print("\n===== STUDYBUDDY CHAT =====")
    print("Type 'exit' to stop.\n")

    while True:

        user_text = input("You: ")

        if user_text.lower().strip() in {"quit", "exit"}:
            print("StudyBuddy: Happy learning! Keep learning. Bye!")
            break

        reply, history = chat(history, user_text)

        print("\nStudyBuddy:", reply)
