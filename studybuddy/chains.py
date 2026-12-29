
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm

llm = get_llm()

# Chain 1: Explain a topic
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an expert AI and Machine Learning teacher. "
        "Explain the given topic specifically in the context of "
        "Artificial Intelligence, Machine Learning and Large Language Models. "
        "Adjust the explanation for a {level} learner. "
        "Use accurate information and stay under 120 words."
    ),
    ("human", "Explain {topic} in the AI context.")
])

explain_chain = explain_prompt | llm | StrOutputParser()


# Chain 2: Generate revision points
revision_prompt = ChatPromptTemplate.from_template(
    "You are an AI and Machine Learning tutor. "
    "Convert the following explanation into exactly 3 accurate, "
    "short revision bullet points. Do not introduce unrelated information.\n\n"
    "Explanation:\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | revision_prompt
    | llm
    | StrOutputParser()
)


if __name__ == "__main__":

    print("\n===== EXPLAIN CHAIN =====")

    result = explain_chain.invoke({
        "level": "college",
        "topic": "Artificial Intelligence"
    })

    print(result)

    print("\n===== STUDY CHAIN BATCH TEST =====")

    topics = [
        {"level": "college", "topic": "Tokens in Large Language Models"},
        {"level": "college", "topic": "Temperature in LLMs"},
        {"level": "college", "topic": "Context Window in LLMs"}
    ]

    results = study_chain.batch(topics)

    for topic, result in zip(topics, results):
        print(f"\nTopic: {topic['topic']}")
        print(result)
        print("-" * 50)
