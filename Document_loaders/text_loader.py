from langchain_community.document_loaders import TextLoader

from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

loader =TextLoader("/Users/abhi/Documents/Gen_AI/Document_loaders/svm.txt", encoding='utf-8')

docs = loader.load()
# print(type(docs))
# print(docs[0])

model = ChatGroq(
    model = "openai/gpt-oss-120b"
)

parser = StrOutputParser()

prompt =PromptTemplate(
    template="Summarize the given text document in easy words \n {text}",
    input_variables=['text']
)

chain =prompt | model | parser

result = chain.invoke({"text":docs[0].page_content})
print(result)