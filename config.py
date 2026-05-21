import os
from dotenv import load_dotenv

load_dotenv()

PDF_PATH = "data/knowledge_base.pdf"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
CHROMA_PERSIST_DIR = "vectorstore"
COLLECTION_NAME = "support_docs"
TOP_K = 3
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
LLM_MODEL = "gpt-3.5-turbo"
CONFIDENCE_THRESHOLD = 0.7