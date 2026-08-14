from src.retriever import retrieve_documents


print("=" * 60)
print("Insurance Policy Retriever")
print("=" * 60)

# User inputs
company = input("Company (Press Enter for All): ").strip()
document_type = input("Document Type (Press Enter for All): ").strip()
question = input("\nAsk a question: ").strip()

# Empty input means no filter
if company == "":
    company = None

if document_type == "":
    document_type = None

results = retrieve_documents(
    query=question,
    k=10,
    company=company,
    document_type=document_type
)

print("\n")
print("=" * 80)
print(f"Retrieved {len(results)} Results")
print("=" * 80)

for i, (doc, score) in enumerate(results, start=1):

    print(f"\nRank #{i}")
    print("-" * 80)

    print(f"Similarity Score : {score:.4f}")
    print(f"Company          : {doc.metadata.get('company')}")
    print(f"Policy           : {doc.metadata.get('policy')}")
    print(f"Document Type    : {doc.metadata.get('document_type')}")
    print(f"Page             : {doc.metadata.get('page', '-') + 1}")

    print("\nContent\n")
    print(doc.page_content[:1000])

print("\n" + "=" * 80)