from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

from langchain_groq import ChatGroq
# dynamic prompt jab single prompt bhena ho toh aise karte hai 
from langchain_core.prompts import PromptTemplate,load_prompt
import streamlit as st

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    
)

st.header("Research tool")
# user_input = st.text_input("Enter your research question:")
paper_input = st.text_input( "Enter your Research Paper Name")
style_input = st.select_slider( "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"] ) 
length_input = st.select_slider( "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"] )

template = load_prompt("/Users/abhi/Documents/Gen_AI/Prompts/template.json")

# if st.button("Summarize") :
#     prompt =template.invoke({"paper_input": paper_input, "style_input": style_input, "length_input": length_input})
#     result =llm.invoke(prompt)
#     st.write(result.content)

            # or

if st.button("Summarize"):
    chain =template | llm
    result=chain.invoke({
        "paper_input": paper_input, "style_input": style_input, "length_input": length_input
    })
    st.write(result.content)
 
