from src.embeddings import get_embedding_model

embedding_model = get_embedding_model()

text = "What is the waiting period for pre-existing diseases?"

embedding = embedding_model.embed_query(text)

print("Embedding Dimension:", len(embedding))

print("\nFirst 10 Values:\n")

print(embedding[:10])