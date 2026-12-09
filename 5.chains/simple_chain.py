from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


model =ChatGroq(
    model="openai/gpt-oss-120b"
)

prompt = PromptTemplate(
    template="""Generate 5 interesting facts about {topic}.
    Put all 5 facts inside ONE string.
    Each fact should be on a different line.""",
    input_variables=["topic"]
)

parser =StrOutputParser()

chain = prompt | model | parser 

result = chain.invoke({"topic" : "cricket"})

print(result)