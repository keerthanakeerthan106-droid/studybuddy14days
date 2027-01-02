
# Day 06 – A Chatbot That Remembers

## Objective
Build a terminal chatbot that maintains conversation history and understands how memory works in LLMs.

## Concepts Learned

- **Stateless LLMs:** LLMs do not automatically remember previous calls.
- **Chat History:** Previous messages are stored and sent again with every request.
- **System Message:** Defines StudyBuddy's personality, behaviour and instructions.
- **Trimming:** Keeps only recent messages to reduce token usage.
- **Context Window:** Models have limits on how much conversation they can process.

## Implementation

Created `studybuddy/chat.py` using:

- LangChain `SystemMessage`
- LangChain `HumanMessage`
- `llm.invoke()`
- Python lists to maintain conversation history
- A trimming rule to control conversation length

StudyBuddy was designed to be friendly, patient and encouraging. It explains concepts simply and asks a check-your-understanding question at the end of explanations.

## Experiment 1 – Without Trimming

Set:

```python
ENABLE_TRIMMING = False
```

I told StudyBuddy my name (SK) and exam date (January 15). After discussing AI Agents, I asked it to recall those details.

**Observation:** StudyBuddy successfully remembered my name and exam date because the complete conversation history was available.

## Experiment 2 – With Trimming

Set:

```python
ENABLE_TRIMMING = True
```

Used the following trimming rule:

```python
updated_history = (
    [updated_history[0]] + updated_history[-4:]
)
```

I repeated the conversation and asked StudyBuddy for my name and exam date.

**Observation:** Older messages were removed from the history. StudyBuddy could no longer reliably recall my original details.

## Comparison

| Without Trimming | With Trimming |
|---|---|
| Complete conversation history | System message + last four messages |
| Earlier details remain available | Older details may disappear |
| More tokens used | Fewer tokens used |

## Key Takeaway

LLMs are stateless. Conversation history gives them context from earlier messages. Trimming helps reduce token usage and manage context length, but it can also cause the chatbot to forget older information.

## Conclusion

Successfully built a terminal chatbot with conversation history and tested the difference between full history and trimmed history.
