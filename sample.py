import os
import streamlit as st
from my_sectret import groq_api_key
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import LLMChain
# combine one chain to another chain
#from langchain_classic.chains import SimpleSequentialChain
from langchain_classic.memory import ConversationBufferMemory


os.environ['GROQ_API_KEY'] = groq_api_key

st.title('Sample Demo of Langchain')
input_text = st.text_input('Ask Anything...')

# Prompt Template

prompt = PromptTemplate(
    input_variables=["message"],
    template="You are my helpful assistant. {message}"
)

# Storing conversations in history
chat_memory = ConversationBufferMemory(input_key="message", memory_key="chat_history")

llm = ChatGroq(
    
    model="qwen/qwen3-32b",
    temperature=0.8,
    verbose=True,
    #output_key="message"
)

chain = LLMChain(prompt=prompt, 
                 llm=llm,
                 output_key="message",
                 #output_key="message",
                 memory=chat_memory,
                 verbose=True
                )

# To combine a single chain to parent chain one...
#parent_chain = SimpleSequentialChain(chains=[chain], verbose=True)

if input_text:
    #r = llm.invoke(input_text)
    r = chain.run({"message": input_text})
    st.write(r)

    with st.expander('Chat History'):
        st.info(chat_memory.buffer)