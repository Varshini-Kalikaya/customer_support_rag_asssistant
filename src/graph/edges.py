def routing_decision(state: dict) -> str:
    
    # Only escalate if NO chunks found at all
    if state.get("num_chunks", 0) == 0:
        print("[Router] No chunks found → Escalating to human")
        return "escalate"
    
    # Only escalate if LLM specifically said it doesn't know
    if state.get("needs_escalation", False):
        answer = state.get("answer", "").lower()
        # Be more strict about when to escalate
        # Only escalate if these EXACT phrases appear
        escalation_phrases = [
            "i don't have enough information",
            "i cannot answer",
            "not found in the context"
        ]
        should_escalate = any(phrase in answer for phrase in escalation_phrases)
        if should_escalate:
            print("[Router] LLM has no answer → Escalating to human")
            return "escalate"
    
    # All other cases → give the answer
    print("[Router] Giving answer directly")
    return "output"