import os
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from app.embeddings.embedding import get_embeddings
def get_vectorstore():
    return Chroma(
        collection_name="risk_controls",
        persist_directory="data/chroma",
        # embedding_function=OpenAIEmbeddings(
        #     api_key=os.getenv("OPENAI_API_KEY")
        # )
        embedding_function=get_embeddings()
    )
