from langchain_community.vectorstores import FAISS
from app.services.loader import load_documents
from app.services.chunker import split_documents
from app.services.embeddings import get_embedding_model


vector_store = None


def create_vector_store():

    global vector_store

    documents = load_documents()

    chunks = split_documents(documents)

    embedding_model = get_embedding_model()

    vector_store = FAISS.from_documents(
        chunks,
        embedding_model
    )

    return vector_store


def get_retriever():

    global vector_store

    if vector_store is None:
        vector_store = create_vector_store()

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 3}
    )

    return retriever