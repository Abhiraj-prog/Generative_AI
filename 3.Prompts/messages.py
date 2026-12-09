# types of messages
# list of messages bhejna ho tab aise karte hai  

from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file  
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

messages = [
    SystemMessage(content="You are a helpful assistant."),
    HumanMessage(content="What is langchain?")
]

model = ChatGroq(
    model="openai/gpt-oss-120b"
)

result =model.invoke(messages)


messages.append(AIMessage(content=result.content))
print(messages)