from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

model = OllamaEmbeddings(
    model="nomic-embed-text"
)

loader = PyMuPDFLoader(
    "/Users/abhi/Documents/Gen_AI/Document_loaders/curriculam.pdf"
)

docs =loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size =300,
    chunk_overlap =50
)

chunks =splitter.split_documents(docs)

vector_store = Chroma(
    embedding_function= model,
    collection_name= "curriculam",
    persist_directory="./Vector_Stores"
)

# stores embedding of document 
if vector_store._collection.count() == 0:
    vector_store.add_documents(chunks)

# similarity search karna 
# agar similiarity search karni hai with score then 
# vector_store.similarity_search_with_score

result =vector_store.similarity_search(
    query =" Advantages of CNNs",
    k = 2
)

for doc in result :
    print(doc.page_content)

print(vector_store._collection.count())