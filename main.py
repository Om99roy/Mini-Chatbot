# Integrate the code with gemini api key

import os
import streamlit as st
from my_sectret import groq_api_key
from langchain_groq import ChatGroq



os.environ['GROQ_API_KEY'] = groq_api_key

st.title('Sample Demo of Langchain')
input_text = st.text_input('Ask Anything...')



llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=groq_api_key,
    temperature=0.8,
)
4
if input_text:
    r = llm.invoke(input_text)
    st.write(r.content)
