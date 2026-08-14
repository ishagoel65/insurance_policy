from src.llm import get_llm

llm = get_llm()

response = llm.invoke(
    "Explain what a waiting period in health insurance means in one sentence."
)

print("\nResponse:\n")
print(response.content)