from langchain_community.tools import tool

@tool
def multiply(a:int , b:int):
    """multiply two numbers"""
    return a*b

result = multiply.invoke({"a":3,"b":4})
print(result)

print(multiply.description)