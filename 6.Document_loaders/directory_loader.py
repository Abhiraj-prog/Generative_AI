from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader


loader = DirectoryLoader(
    path='',
    glob='**/*',
    loader_cls=PyPDFLoader
)

# use lazy load when data is very much 

docs =loader.lazy_load()

for document in docs:
    print(document.metadata)