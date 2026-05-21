from src.ingestion.embedder import load_vectorstore
from config import TOP_K

def retrieve_chunks(query: str):
    print(f"[Retriever] Searching for: '{query}'")
    vectorstore = load_vectorstore()
    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": TOP_K}
    )
    chunks = retriever.invoke(query)
    print(f"[Retriever] Found {len(chunks)} chunks.")
    return chunks