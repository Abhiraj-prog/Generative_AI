from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage,SystemMessage,AIMessage

model = ChatGroq(
    model="openai/gpt-oss-120b"
)

# chat history
chat_history = [
    SystemMessage(content ="You are a helpful assistant.")
]


while True :
    user_input =input("You : " )
    chat_history.append(HumanMessage(content=user_input))
    if user_input =="exit":
        break
    result =model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("Bot : ", result.content)

print(chat_history)