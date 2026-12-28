
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()


def get_llm(temperature=0.3):
    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        return ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=temperature,
            api_key=os.getenv("GROQ_API_KEY")
        )

    elif provider == "ollama":
        return ChatOllama(
            model="llama3.2:1b",
            temperature=temperature
        )

    else:
        raise ValueError(
            "Invalid LLM_PROVIDER. Choose 'groq' or 'ollama'."
        )


if __name__ == "__main__":
    llm = get_llm()

    reply = llm.invoke([
        ("system", "You are a patient teacher for beginners."),
        ("human", "Explain what an LLM is in 3 short lines.")
    ])

    print("Provider:", os.getenv("LLM_PROVIDER", "groq"))
    print("AI Response:", reply.content)
