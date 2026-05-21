from src.retrieval.retriever import retrieve_chunks
from src.llm.generator import generate_answer
from src.hitl.escalation import escalate_to_human

def retrieve_node(state: dict) -> dict:
    print("\n[Node: Retrieve] Searching knowledge base...")
    chunks = retrieve_chunks(state["query"])
    state["chunks"] = chunks
    state["num_chunks"] = len(chunks)
    return state

def generate_node(state: dict) -> dict:
    print("\n[Node: Generate] Asking LLM...")
    result = generate_answer(state["query"], state["chunks"])
    state["answer"] = result["answer"]
    state["needs_escalation"] = result["needs_escalation"]
    return state

def output_node(state: dict) -> dict:
    print("\n" + "="*60)
    print("✅ ANSWER:")
    print(state["answer"])
    print("="*60)
    state["status"] = "completed"
    return state

def escalate_node(state: dict) -> dict:
    print("\n[Node: Escalate] AI not confident, asking human...")
    human_response = escalate_to_human(
        state["query"],
        state.get("answer", "")
    )
    state["answer"] = human_response
    state["status"] = "escalated"
    return state