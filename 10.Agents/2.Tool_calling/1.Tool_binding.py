
from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage

@tool
def multiply(a:int,b:int):
    """Given two numbers this tool returns their product"""
    return a*b

llm = ChatGroq(
    model = "openai/gpt-oss-120b"
)

llm_with_tools=llm.bind_tools([multiply])

#  llm bas suggest karta hai ki konsa tool use karna hai wo khud tool use nhi karta
# print(llm_with_tools.invoke("Can you multiply 3 with 10").tool_calls)

# tool caaling
query = HumanMessage(content="Can you multiply 3 with 10")
messages =[query]

result = llm_with_tools.invoke(messages)

messages.append(result)

# tool execution
tool_result = multiply.invoke(result.tool_calls[0])

messages.append(tool_result)

print(llm_with_tools.invoke(messages).content)