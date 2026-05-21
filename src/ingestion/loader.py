from langchain_community.document_loaders import PyPDFLoader

def load_pdf(pdf_path: str):
    print(f"[Loader] Loading PDF: {pdf_path}")
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    print(f"[Loader] Loaded {len(documents)} pages.")
    return documents