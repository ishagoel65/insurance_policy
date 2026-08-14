from pathlib import Path
import shutil

from src.config import RAW_POLICY_DIR, VECTOR_DB_DIR
from src.pdf_loader import load_all_pdfs
from src.text_splitter import split_documents
from src.embeddings import get_embedding_model

from langchain_chroma import Chroma


def build_vector_database():

    print("=" * 60)
    print("Insurance Policy Vector Database Builder")
    print("=" * 60)

    # Remove old vector database
    if VECTOR_DB_DIR.exists():
        print("\nRemoving old vector database...")
        shutil.rmtree(VECTOR_DB_DIR)

    VECTOR_DB_DIR.mkdir(parents=True, exist_ok=True)

    # Load PDFs
    print("\nLoading policy documents...\n")

    documents = load_all_pdfs(RAW_POLICY_DIR)

    print(f"\nTotal Pages Loaded : {len(documents)}")

    # Split documents
    print("\nSplitting documents into chunks...")

    chunks = split_documents(documents)

    print(f"Total Chunks Created : {len(chunks)}")

    # Embedding model
    print("\nLoading embedding model...")

    embedding_model = get_embedding_model()

    # Create vector database
    print("\nCreating Chroma Vector Database...")

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=str(VECTOR_DB_DIR),
    )

    print("\n" + "=" * 60)
    print("Vector Database Created Successfully!")
    print("=" * 60)

    print(f"\nDatabase Location : {VECTOR_DB_DIR}")
    print(f"Total Pages       : {len(documents)}")
    print(f"Total Chunks      : {len(chunks)}")


if __name__ == "__main__":
    build_vector_database()