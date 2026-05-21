from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
import os

def generate_answer(query: str, chunks: list) -> dict:
    if not chunks:
        return {
            "answer": "I don't have enough information to answer that.",
            "has_context": False,
            "needs_escalation": True
        }

    context = "\n\n---\n\n".join([chunk.page_content for chunk in chunks])

    prompt = f"""You are a helpful customer support assistant.
Use the context below to answer the question as best as you can.
If the context has ANY relevant information, use it to give a helpful answer.
Only say "I don't have enough information" if the context has 
absolutely nothing related to the question.

CONTEXT:
{context}

QUESTION: {query}

ANSWER:"""

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0
    )

    response = llm.invoke([HumanMessage(content=prompt)])
    answer = response.content

    needs_escalation = "i don't have enough information" in answer.lower()

    return {
        "answer": answer,
        "has_context": True,
        "needs_escalation": needs_escalation
    }