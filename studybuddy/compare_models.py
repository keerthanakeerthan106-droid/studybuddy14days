
import time
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
from dotenv import load_dotenv
import os

load_dotenv()

models = {
    "Groq GPT-OSS 120B": ChatGroq(
        model="openai/gpt-oss-120b",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0
    ),
    "Groq GPT-OSS 20B": ChatGroq(
        model="openai/gpt-oss-20b",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0
    ),
    "Local Llama 3.2 1B": ChatOllama(
        model="llama3.2:1b",
        temperature=0
    )
}

prompts = [
    "What is Generative AI? Explain in simple words.",
    "What is an AI Agent? Give one real-world example.",
    "Explain how Machine Learning works in three lines."
]

for prompt in prompts:
    print("\n" + "=" * 60)
    print("PROMPT:", prompt)

    for name, model in models.items():
        start = time.time()

        try:
            response = model.invoke(prompt)
            elapsed = time.time() - start

            print("\nMODEL:", name)
            print("TIME:", round(elapsed, 2), "seconds")
            print("ANSWER:", response.content)

        except Exception as e:
            print("\nMODEL:", name)
            print("ERROR:", str(e))
