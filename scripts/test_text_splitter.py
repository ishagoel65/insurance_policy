from src.config import RAW_POLICY_DIR
from src.pdf_loader import load_all_pdfs
from src.text_splitter import split_documents

documents = load_all_pdfs(RAW_POLICY_DIR)

chunks = split_documents(documents)

print("=" * 60)
print(f"Original Pages : {len(documents)}")
print(f"Total Chunks   : {len(chunks)}")
print("=" * 60)

print("\nMetadata of First Chunk:\n")

print(chunks[0].metadata)

print("\n")

print("=" * 60)
print("First Chunk")
print("=" * 60)

print(chunks[0].page_content)

print("\n")

print("=" * 60)
print("Second Chunk")
print("=" * 60)

print(chunks[1].page_content)