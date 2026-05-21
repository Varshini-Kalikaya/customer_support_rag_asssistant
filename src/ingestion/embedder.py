from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from config import EMBEDDING_MODEL, CHROMA_PERSIST_DIR, COLLECTION_NAME

def get_embedding_model():
    print(f"[Embedder] Loading embedding model...")
    return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

def store_embeddings(chunks):
    print(f"[Embedder] Creating embeddings for {len(chunks)} chunks...")
    embedding_model = get_embedding_model()
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        collection_name=COLLECTION_NAME,
        persist_directory=CHROMA_PERSIST_DIR
    )
    print(f"[Embedder] Saved to ChromaDB!")
    return vectorstore

def load_vectorstore():
    embedding_model = get_embedding_model()
    vectorstore = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedding_model,
        persist_directory=CHROMA_PERSIST_DIR
    )
    return vectorstore