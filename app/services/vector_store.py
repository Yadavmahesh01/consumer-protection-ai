from langchain_community.vectorstores import FAISS
from app.services.loader import load_documents
from app.services.chunker import split_documents
from app.services.embeddings import get_embedding_model
import os

VECTOR_DB_PATH = "faiss_index"

vector_store = None


def create_vector_store():
    global vector_store

    print("Loading documents...")
    documents = load_documents()

    if not documents:
        raise ValueError("No documents loaded!")

    print(f"Loaded {len(documents)} documents")

    print("Splitting documents...")
    chunks = split_documents(documents)

    print(f"Created {len(chunks)} chunks")

    print("Creating embeddings...")
    embedding_model = get_embedding_model()

    print("Creating FAISS vector store...")
    vector_store = FAISS.from_documents(chunks, embedding_model)

    # ✅ Save locally (IMPORTANT)
    vector_store.save_local(VECTOR_DB_PATH)

    print("Vector store created and saved!")

    return vector_store


def load_vector_store():
    global vector_store

    embedding_model = get_embedding_model()

    if os.path.exists(VECTOR_DB_PATH):
        print("Loading existing FAISS index...")
        vector_store = FAISS.load_local(
            VECTOR_DB_PATH,
            embedding_model,
            allow_dangerous_deserialization=True
        )
        print("Loaded existing vector store")
    else:
        print("No existing DB found. Creating new one...")
        vector_store = create_vector_store()

    return vector_store


def get_retriever():
    global vector_store

    if vector_store is None:
        vector_store = load_vector_store()

    return vector_store.as_retriever(search_kwargs={"k": 3})