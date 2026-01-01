from app.vectorstore.chroma import get_vectorstore
from app.evidence.markdown_writer import write_evidence
from langchain_community.chat_models import ChatOllama
import os

print("OPENAI KEY FOUND:", bool(os.getenv("OPENAI_API_KEY")))


def generate_evidence(control):
    llm = ChatOllama(model="llama3.1:8b", temperature=0)
    retriever = get_vectorstore().as_retriever()

    context_docs = retriever.invoke(control["description"])
    context = "\n".join(doc.page_content for doc in context_docs)

    prompt = f"""
Using the following context, generate an implementation summary.

Context:
{context}

Control:
{control['description']}
"""

    response = llm.invoke(prompt).content
    write_evidence(control, response)


def answer_question(question: str):
    print("QUESTION:", question)
    llm = ChatOllama(model="llama3.1:8b", temperature=0)
    retriever = get_vectorstore().as_retriever()

    docs = retriever.invoke(question)
    print("DOCS FOUND:", len(docs))

    context = "\n".join(doc.page_content for doc in docs)

    prompt = f"""
You are a risk compliance assistant.

Answer the question using ONLY the context below.

Context:
{context}

Question:
{question}
"""

    return llm.invoke(prompt).content


print("LLM RESPONSE OK")
