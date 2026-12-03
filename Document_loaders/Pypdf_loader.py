from langchain_community.document_loaders import PyMuPDFLoader

loader = PyMuPDFLoader(
    "/Users/abhi/Documents/Gen_AI/Document_loaders/curriculam.pdf"
)

docs = loader.load()
print(len(docs))
print(docs[0].page_content)