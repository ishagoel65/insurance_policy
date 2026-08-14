import shutil

from langchain_chroma import Chroma

from src.config import VECTOR_DB_DIR
from src.embeddings import get_embedding_model


def create_vector_store(documents):
    """
    Create a fresh Chroma vector database.
    """

    if VECTOR_DB_DIR.exists():
        shutil.rmtree(VECTOR_DB_DIR)

    embedding_model = get_embedding_model()

    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embedding_model,
        persist_directory=str(VECTOR_DB_DIR)
    )

    return vector_store


def load_vector_store():
    """
    Load an existing vector database.
    """

    embedding_model = get_embedding_model()

    return Chroma(
        persist_directory=str(VECTOR_DB_DIR),
        embedding_function=embedding_model
    )