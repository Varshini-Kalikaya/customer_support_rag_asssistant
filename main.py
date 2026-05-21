import os
from src.ingestion.loader import load_pdf
from src.ingestion.chunker import chunk_documents
from src.ingestion.embedder import store_embeddings
from src.graph.workflow import build_graph
from config import PDF_PATH, CHROMA_PERSIST_DIR

def run_ingestion():
    print("\n📥 Loading and processing your PDF...")
    documents = load_pdf(PDF_PATH)
    chunks = chunk_documents(documents)
    store_embeddings(chunks)
    print("\n✅ PDF processed! Knowledge base is ready.")

def run_chatbot():
    print("\n🤖 Customer Support Bot is ready!")
    print("Type your question. Type 'quit' to exit.\n")
    app = build_graph()

    while True:
        query = input("You: ").strip()
        if query.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
        if not query:
            continue

        initial_state = {
            "query": query,
            "chunks": [],
            "answer": "",
            "needs_escalation": False,
            "num_chunks": 0,
            "status": "started"
        }

        final_state = app.invoke(initial_state)
        print(f"\n[Status: {final_state.get('status')}]\n")

def main():
    if not os.path.exists(CHROMA_PERSIST_DIR):
        print("First time setup — processing PDF...")
        run_ingestion()
    else:
        print("Knowledge base already exists.")
        choice = input("Re-process PDF? (yes/no): ").strip().lower()
        if choice == 'yes':
            run_ingestion()

    run_chatbot()

if __name__ == "__main__":
    main()