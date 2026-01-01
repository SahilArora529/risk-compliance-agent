from pathlib import Path
from langchain_community.document_loaders import TextLoader, DirectoryLoader

BASE_DIR = Path(__file__).resolve().parents[2]  # risk-compliance-agent
CONTEXT_DIR = BASE_DIR / "context_docs"

def load_context():
    loader = DirectoryLoader(
        path=str(CONTEXT_DIR),
        glob="data_encryption.txt",
        loader_cls=TextLoader
    )
    return loader.load()
