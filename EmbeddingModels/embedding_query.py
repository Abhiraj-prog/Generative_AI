from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
    
)

text = "Artificial Intelligence is a technology that enables machines to learn."

result = embeddings.embed_query(text)

print(result)
print("Vector length:", len(result))