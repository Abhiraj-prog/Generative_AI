import os

from dotenv import load_dotenv
load_dotenv()
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

model = ChatGroq(
    model ="openai/gpt-oss-120b"
)

# http request laane ke liye import request
import requests


from langchain_core.tools import InjectedToolArg
from typing import Annotated
@tool
def get_conversion_factor(base_currency : str , target_currency : str) -> float:
    """this function fetches the currency conversion factor between base currency and target currency"""

    api_key = os.environ["EXCHANGE_RATE_API_KEY"]
    url = f"https://v6.exchangerate-api.com/v6/{api_key}/pair/{base_currency}/{target_currency}"
    response = requests.get(url)

    return response.json()
@tool
def convert_currency(base_currency_value : int , conversion_rate : Annotated[float,InjectedToolArg]) -> float:
    """this function converts the base currency value to target currency given the conversion rate"""

    return base_currency_value * conversion_rate


llm_with_tools = model.bind_tools([get_conversion_factor,convert_currency])

messages = [
    HumanMessage(
        "What is the conversion factor between USD and INR, "
        "and convert 10 dollars to rupees. "
        "Give the final answer in one short sentence only. "
        "Do not use formulas, explanations, or markdown."
    )
]

ai_message = llm_with_tools.invoke(messages)
messages.append(ai_message)

ai_message.tool_calls
# [{'name': 'get_conversion_factor',
#   'args': {'base_currency': 'INR', 'target_currency': 'USD'},
#   'id': 'call_PKL8v7zwmphzNel0MnvjjGvY',
#   'type': 'tool_call'},
#  {'name': 'convert_currency',
#   'args': {'base_currency_value': 10},
#   'id': 'call_vRdld30yHTKFGcTQPumgzH5u',
#   'type': 'tool_call'}]

import json
for tool_call in ai_message.tool_calls :
    # execute the first 1st tool and get the value of conversion rate
    if tool_call['name'] == 'get_conversion_factor':
        tool_message1 = get_conversion_factor.invoke(tool_call)

        # fetch the conversion rate
        conversion_rate = json.loads(tool_message1.content)['conversion_rate']
        messages.append(tool_message1)

    # execute the 2nd tool using the conversion rate from tool 1
    if tool_call['name'] == 'convert_currency':
         # fetch the current arg
        tool_call['args']['conversion_rate'] = conversion_rate
        tool_message2 = convert_currency.invoke(tool_call)
        messages.append(tool_message2)

result = llm_with_tools.invoke(messages).content
print(result)
