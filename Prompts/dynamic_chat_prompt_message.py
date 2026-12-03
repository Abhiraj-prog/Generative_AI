from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

model = ChatGroq(
    model ="openai/gpt-oss-120b",
)

chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful {domain} expert.'),
    ('human', 'Explain in Simple words what is {topic}')
    
    # aise use nhi karna jaise neeche kiya hai hai 
    # SystemMessage(content="You are a helpful {domain} expert."),
    # HumanMessage(content="Explain in Simple words what is {topic}")

])

prompt =chat_template.invoke({
    "domain" : "cricket",
    "topic" : "Full toss ball"
})

print(prompt.messages)

# result =model.invoke(prompt)
# print(result)
