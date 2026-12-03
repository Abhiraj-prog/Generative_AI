from langchain_community.document_loaders import WebBaseLoader
from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

url ='https://www.amazon.in/Apple-2026-MacBook-Laptop-chip/dp/B0GR6J183B?th=1'

loader =WebBaseLoader(url)

docs =loader.load()
# print(docs[0].page_content)

model = ChatGroq(
    model = "openai/gpt-oss-120b"
)

parser = StrOutputParser()

prompt =PromptTemplate(
    template="Answer the following question \n {question} from the following text \n {text}",
    input_variables=['question','text']
)

chain = prompt | model | parser
result =chain.invoke({"question" : "What is the current price and peak brightness of this product","text":docs[0].page_content[:20000]})
print(result)