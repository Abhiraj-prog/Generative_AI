from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(
    model="nomic-embed-text",
    dimensions=32,
)
documents =[
    "Delhi is capital of India.",
    "Artificial Intelligence is a technology that enables machines to learn.",
    "Python is a programming language."
]

result = embeddings.embed_documents(documents)

print("Number of documents:", len(result))
print("Vector length:", len(result[0]))