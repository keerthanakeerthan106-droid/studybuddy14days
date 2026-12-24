
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm(temperature=0.3):
    return ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=temperature,
        api_key=os.getenv("GROQ_API_KEY")
    )


if __name__ == "__main__":

    question = "Explain what an LLM is in 3 short lines."

    # Three different system messages
    prompts = [
        "You are a patient teacher for beginners.",
        "You are a strict examiner. Explain precisely.",
        "You are a friendly person who explains everything using cricket examples."
    ]

    # Test three different roles
    for prompt in prompts:
        print("\n" + "=" * 50)
        print("SYSTEM:", prompt)

        llm = get_llm(temperature=0.3)

        reply = llm.invoke([
            ("system", prompt),
            ("human", question)
        ])

        print("AI:", reply.content)

    # Temperature comparison
    print("\n" + "=" * 50)
    print("TEMPERATURE 0")

    llm = get_llm(temperature=0)
    reply = llm.invoke([
        ("system", "You are a friendly teacher."),
        ("human", question)
    ])
    print(reply.content)

    print("\n" + "=" * 50)
    print("TEMPERATURE 1")

    llm = get_llm(temperature=1)
    reply = llm.invoke([
        ("system", "You are a friendly teacher."),
        ("human", question)
    ])
    print(reply.content)
