
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.2:1b",
    temperature=0
)

reply = llm.invoke(
    "What is Generative AI? Explain in one line."
)

print("Ollama Response:")
print(reply.content)
