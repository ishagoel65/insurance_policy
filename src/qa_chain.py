from src.retriever import retrieve_documents
from src.llm import get_llm


def ask_question(question: str):
    """
    Retrieve relevant policy chunks and generate an answer.
    """

    results = retrieve_documents(question)

    context = ""

    sources = []
    seen = set()

    for doc, score in results:

        context += doc.page_content + "\n\n"

        source = (
            doc.metadata["company"],
            doc.metadata["policy"],
            doc.metadata["page"] + 1,
        )

        if source not in seen:
            seen.add(source)

            sources.append(
                {
                    "company": source[0],
                    "policy": source[1],
                    "page": source[2],
                }
            )

    prompt = f"""
You are an expert Insurance Policy Assistant.

Answer the user's question ONLY using the provided policy context.

Instructions:
- Give a clear and concise answer.
- Summarize the information instead of copying sentences.
- Do not invent information.
- If the answer is not present, reply:
  "I could not find this information in the policy document."

Context:
{context}

Question:
{question}

Answer:
"""

    llm = get_llm()

    response = llm.invoke(prompt)

    return response.content, sources