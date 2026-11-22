import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

st.title("Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

    st.session_state.messages.append(SystemMessage(content="You are a helpful assistant."))

    
# display chat messages from history on app rerun
for message in st.session_state.messages:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.markdown(message.content)
    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(message.content)

prompt = st.chat_input("How are you?")

if prompt:
    with st.chat_message("user"):
        st.markdown(prompt)
    
        st.session_state.messages.append(HumanMessage(content=prompt))
    
    llm = ChatGoogleGenerativeAI(model='gemini-flash-latest', temperature=1)
    result = llm.invoke(st.session_state.messages).content

    with st.chat_message("assistant"):
        st.markdown(result)

        st.session_state.messages.append(AIMessage(content=result))