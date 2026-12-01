import os
import shutil
import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage
from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationalRetrievalChain

# ---------------------- App Configuration ----------------------
def configure_page():
    st.set_page_config(
        page_title="Web Chat App",
        page_icon="🌐",
        layout="centered",
        initial_sidebar_state="expanded",
    )
    st.title("🌐 Chat with a Website")


def initialize_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "conversation" not in st.session_state:
        st.session_state.conversation = None
    if "url_processed" not in st.session_state:
        st.session_state.url_processed = None
    if "persist_directory" not in st.session_state:
        st.session_state.persist_directory = None


# ---------------------- Model Setup ----------------------
@st.cache_resource
def get_chat_model():
    return ChatOllama(
        model="llama3.2",
        streaming=False
    )



@st.cache_resource
def get_embeddings():
    return OllamaEmbeddings(
        model="embeddinggemma"
    )


# ---------------------- URL Processing ----------------------
def process_url(url: str):
    documents = load_website(url)
    chunks = split_documents(documents)
    persist_directory = create_chroma_persist_directory()
    vectorstore = create_vectorstore(chunks, persist_directory)
    return vectorstore


def load_website(url):
    loader = WebBaseLoader(url)
    return loader.load()


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    return splitter.split_documents(documents)


def create_chroma_persist_directory():
    persist_directory = "db_web"
    st.session_state.persist_directory = persist_directory
    return persist_directory


def create_vectorstore(chunks, persist_directory):
    embeddings = get_embeddings()
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=persist_directory
    )
    vectorstore.persist()
    return vectorstore


# ---------------------- Conversation Chain ----------------------
def initialize_conversation(vectorstore):
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True
    )

    conversation = ConversationalRetrievalChain.from_llm(
        llm=get_chat_model(),
        retriever=vectorstore.as_retriever(search_kwargs={"k": 2}),
        memory=memory,
        verbose=False
    )
    return conversation


# ---------------------- Chat UI ----------------------
def display_chat_messages():
    for msg in st.session_state.messages:
        if isinstance(msg, HumanMessage):
            with st.chat_message("user"):
                st.write(msg.content)
        elif isinstance(msg, AIMessage):
            with st.chat_message("assistant"):
                st.write(msg.content)


def handle_user_input(conversation):
    if prompt := st.chat_input("Ask something from the website"):
        st.session_state.messages.append(HumanMessage(content=prompt))

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):
            try:
                response = conversation({"question": prompt})
                answer = response["answer"]
            except Exception as e:
                answer = f"Error: {e}"

            st.write(answer)
            st.session_state.messages.append(AIMessage(content=answer))


# ---------------------- Utilities ----------------------
def cleanup_chroma_db():
    persist_directory = st.session_state.get("persist_directory")
    if persist_directory and os.path.exists(persist_directory):
        shutil.rmtree(persist_directory)


# ---------------------- Main App ----------------------
def main():
    configure_page()
    initialize_session_state()

    url = st.text_input("Enter Website URL")

    if url:
        if st.session_state.url_processed != url:
            with st.spinner("Processing website..."):
                cleanup_chroma_db()
                vectorstore = process_url(url)
                st.session_state.conversation = initialize_conversation(vectorstore)
                st.session_state.url_processed = url
                st.session_state.messages = []
                st.success("Website processed successfully!")

    if st.session_state.conversation:
        display_chat_messages()
        handle_user_input(st.session_state.conversation)


if __name__ == "__main__":
    main()

