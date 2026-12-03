from dotenv import load_dotenv
load_dotenv()
import streamlit as st
import tempfile
from langchain_groq import ChatGroq
from langchain_ollama import OllamaEmbeddings
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_classic.retrievers.multi_query import MultiQueryRetriever
from langchain_chroma import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

llm = ChatGroq(
    model="openai/gpt-oss-120b"
)

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

parser =StrOutputParser()

uploaded_files = st.file_uploader(
    "Upload your pdf",
    type=["pdf"],
    accept_multiple_files= True
)

prompt = PromptTemplate(
    template="""You are a helpful PDF assistant.

    Answer the user's question using ONLY the provided context.

    If the answer is not present in the context, say:
    "I could not find the answer in the uploaded PDF."

    Context:
    {context}

    Question:
    {question}
    """,
    input_variables=["context", "question"]
)

all_docs = []
# Check karta hai ki user ne koi PDF upload ki hai ya nahi
if uploaded_files:

    all_docs = []

    for uploaded_file in uploaded_files:

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(uploaded_file.getvalue())
            temp_path = temp_file.name

        loader = PyPDFLoader(temp_path)
        docs = loader.load()

        all_docs.extend(docs)

    st.write(f"Total pages loaded: {len(all_docs)}")

    # -------------------------
    # Text Splitting
    # -------------------------

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(all_docs)

    # -------------------------
    # ChromaDB
    # -------------------------

    vector_store = Chroma(
        embedding_function=embeddings,
        collection_name="pdf_chatbot",
        persist_directory="./chroma_db"
    )

    if vector_store._collection.count() == 0:
        vector_store.add_documents(chunks)

    # -------------------------
    # Retriever
    # -------------------------

    retriever = MultiQueryRetriever.from_llm(
        retriever=vector_store.as_retriever(
            search_type="mmr",
            search_kwargs={
                "k": 5,
                "fetch_k": 20
            }
        ),
        llm=llm
    )
    # chain
    chain = (
    {
    "context" : retriever,
    "question" : RunnablePassthrough()
    }
    |prompt
    |llm
    |parser
)

question = st.chat_input("Ask something about your PDF...")

if question:
    result = chain.invoke(question)
    st.write(result)