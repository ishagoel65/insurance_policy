from src.qa_chain import ask_question

question = input("Ask a question: ")

answer, sources = ask_question(question)

print("\n")
print("=" * 80)

print("ANSWER\n")

print(answer)

print("\n")
print("=" * 80)

print("SOURCES\n")

for source in sources:

    print(
        f"{source['company']} | "
        f"{source['policy']} | "
        f"Page {source['page']}"
    )