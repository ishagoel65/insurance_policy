from src.vector_store import load_vector_store


def retrieve_documents(
    query: str,
    k: int = 10,
    company: str = None,
    document_type: str = None,
):
    """
    Retrieve the most relevant documents with optional metadata filters.
    """

    vector_store = load_vector_store()

    filters = {}

    if company:
        filters["company"] = company

    if document_type:
        filters["document_type"] = document_type

    if filters:
        results = vector_store.similarity_search_with_score(
            query=query,
            k=k,
            filter=filters
        )
    else:
        results = vector_store.similarity_search_with_score(
            query=query,
            k=k
        )

    return results