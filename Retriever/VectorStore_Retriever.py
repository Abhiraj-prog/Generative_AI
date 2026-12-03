from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_core.documents import Document

# 1. Documents
docs = [
    Document(page_content="CNNs are useful for image processing."),
    Document(page_content="CNNs use parameter sharing and local connectivity."),
    Document(page_content="RNNs are commonly used for sequential data.")
]

# 2. Embedding model
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# 3. Vector store
vector_store = Chroma(
    embedding_function= embeddings,
    collection_name= "curriculam",
    persist_directory="./Vector_Stores"
)

# 4. Add documents to vector store
# vector_store.add_documents(docs)

# 5. Vector store → Retriever
retriever = vector_store.as_retriever(
    search_kwargs={"k": 2}
)

# 6. Retrieve relevant documents
results = retriever.invoke("What are the advantages of CNNs?")

# 7. Print retrieved content
for doc in results:
    print(doc.page_content)

