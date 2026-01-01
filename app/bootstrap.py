from dotenv import load_dotenv
import os
load_dotenv(override=True)
print("OPENAI_API_KEY USED:", os.getenv("OPENAI_API_KEY"))

from app.ingestion.context_loader import load_context
from app.ingestion.embedder import embed_documents

def bootstrap():
    docs = load_context()
    print(f"Loaded {len(docs)} documents")
    embed_documents(docs)
    print("Embedding completed")
