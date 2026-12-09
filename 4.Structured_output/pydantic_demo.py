from dotenv import load_dotenv
load_dotenv()

# from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
from pydantic import BaseModel,Field
from typing import Optional,Literal

model = ChatOllama(
    model="gemma4:e2b"
)
# model = ChatGroq(
#     model="openai/gpt-oss-120b"
# )

class Review (BaseModel):
    summary : str = Field(description="Give brief summary of the review")
    sentiment :Literal["pos","neg","neutral"] =Field(description="Return the sentiment of the review")
    pros :Optional[list[str]] =Field(description="Write down all the pros inside a list")
    cons :Optional[list[str]] =Field(description="Write down all the cons inside a list")
    name :Optional[str] =Field(description="write the name of the reviewer")

structured_model =model.with_structured_output(Review)

result =structured_model.invoke("""I recently upgraded to the Samsung Galaxy S24 Ultra, and I must say, it’s an absolute powerhouse! The Snapdragon 8 Gen 3 processor makes everything lightning fast—whether I’m gaming, multitasking, or editing photos. The 5000mAh battery easily lasts a full day even with heavy use, and the 45W fast charging is a lifesaver.

The S-Pen integration is a great touch for note-taking and quick sketches, though I don't use it often. What really blew me away is the 200MP camera—the night mode is stunning, capturing crisp, vibrant images even in low light. Zooming up to 100x actually works well for distant objects, but anything beyond 30x loses quality.

However, the weight and size make it a bit uncomfortable for one-handed use. Also, Samsung’s One UI still comes with bloatware—why do I need five different Samsung apps for things Google already provides? The $1,300 price tag is also a hard pill to swallow.

Pros:
Insanely powerful processor (great for gaming and productivity)
Stunning 200MP camera with incredible zoom capabilities
Long battery life with fast charging
S-Pen support is unique and useful
                                 
Review by Nitish Singh
""")

print(result)