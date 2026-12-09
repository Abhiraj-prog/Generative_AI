from langchain_ollama import ChatOllama

model = ChatOllama(
    model="gemma4:e2b",
    temperature=0
)

result = model.invoke("joke on chatgpt")

print(result.content)