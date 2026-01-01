from app.vectorstore.chroma import get_vectorstore

def embed_documents(docs):
    vs = get_vectorstore()
    vs.add_documents(docs)
    vs.persist()
