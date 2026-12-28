
# Day 03 – Open and Closed Models: Groq and Ollama

## Objective
Compare cloud-based Groq models with a locally running Ollama model using the same three prompts.

## Models Tested
1. Groq GPT-OSS 120B
2. Groq GPT-OSS 20B
3. Local Llama 3.2 1B using Ollama

## Prompts Used
1. What is Generative AI? Explain in simple words.
2. What is an AI Agent? Give one real-world example.
3. Explain how Machine Learning works in three lines.

## Model Comparison

| Model | Prompt 1 | Prompt 2 | Prompt 3 | Average Time |
|---|---:|---:|---:|---:|
| Groq GPT-OSS 120B | 2.87s | 1.85s | 1.10s | 1.94s |
| Groq GPT-OSS 20B | 1.45s | 1.67s | 1.04s | 1.39s |
| Ollama Llama 3.2 1B | 19.15s | 21.48s | 6.60s | 15.74s |

## Quality Scores (1–5)

| Model | Quality Score |
|---|---:|
| Groq GPT-OSS 120B | 5 |
| Groq GPT-OSS 20B | 4 |
| Ollama Llama 3.2 1B | 4 |

*Scores are my evaluation based on clarity, relevance and completeness.*

## Open-Weight vs Closed Models

- Open-weight models allow users to access model weights and run or customize them, subject to their licenses.
- Closed models do not provide public access to their underlying weights.

## Cloud vs Local Models

- Groq runs models in the cloud and provides fast responses through an API.
- Ollama runs models locally, offering more control over data and offline use after downloading the model.

## LangChain Ecosystem

- langchain-core: Core interfaces and abstractions.
- langchain: Components for building LLM applications.
- langchain-groq: Groq integration.
- langchain-ollama: Ollama integration.
- LangGraph: Building stateful, multi-step agent workflows.
- LangSmith: Debugging, tracing and evaluating LLM applications.

## Final Observation

Groq GPT-OSS 20B was the fastest in my experiment. GPT-OSS 120B provided detailed responses, while local Llama 3.2 1B worked without depending on a cloud API.

## Conclusion

Different models have different strengths. Model selection depends on response quality, speed, cost, privacy and available resources.
