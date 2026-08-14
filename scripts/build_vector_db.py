from src.config import RAW_POLICY_DIR
from src.pdf_loader import load_all_pdfs
from src.text_splitter import split_documents
from src.vector_store import create_vector_store


print("=" * 60)
print("Loading PDFs...")
print("=" * 60)

documents = load_all_pdfs(RAW_POLICY_DIR)

print(f"\nLoaded {len(documents)} pages.")

print("\nSplitting into chunks...")

chunks = split_documents(documents)

print(f"Created {len(chunks)} chunks.")

print("\nCreating Chroma Vector Database...")

create_vector_store(chunks)

print("\nVector database created successfully!")