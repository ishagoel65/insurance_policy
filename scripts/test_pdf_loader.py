from pprint import pprint

from src.config import RAW_POLICY_DIR
from src.pdf_loader import load_all_pdfs

documents = load_all_pdfs(RAW_POLICY_DIR)

print("\nTotal Pages:", len(documents))

print("\nMetadata:\n")

pprint(documents[0].metadata)