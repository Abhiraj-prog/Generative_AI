#  MMR (Maximum Margin Retriever) --> Is a retreiver that thinks how we can pick results that are not only relevant to the query but also different from each other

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
    collection_name="my_collection",
    embedding_function=embeddings,
    persist_directory="./Retriever"
)

# 4. Add documents to vector store
vector_store.add_documents(docs)


# Enable MMR in the retriever
retriever = vector_store.as_retriever(
    search_type="mmr",                   # <-- This enables MMR
    search_kwargs={"k": 3, "lambda_mult": 0.5}  # k = top results, lambda_mult = relevance-diversity balance
)