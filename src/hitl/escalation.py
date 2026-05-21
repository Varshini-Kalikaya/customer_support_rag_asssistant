def escalate_to_human(query: str, ai_attempt: str = "") -> str:
    print("\n" + "="*60)
    print("⚠️  ESCALATING TO HUMAN AGENT")
    print("="*60)
    print(f"Customer Question: {query}")
    if ai_attempt:
        print(f"AI tried to say: {ai_attempt}")
    print("\n[HUMAN AGENT] Type your response:")
    human_response = input("Agent: ").strip()
    if not human_response:
        human_response = "A human agent will contact you shortly."
    return human_response