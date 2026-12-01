from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

st.header("Research Tool")

llm = ChatGoogleGenerativeAI(model="gemini-flash-lite-latest")
user_input = st.text_input("Enter your prompt")
if st.button("Summrize"):
    response = llm.invoke(user_input)
    st.write(response.content)