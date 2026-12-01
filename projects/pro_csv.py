import os
import shutil
import tempfile
import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_community.document_loaders import CSVLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_classic.memory import ConversationBufferMemory
from langchain_classic.chains import ConversationalRetrievalChain

load_dotenv()

# ---------------------- App Configuration ----------------------
def configure_page():
    st.set_page_config(
        page_title="CSV Chat App",
        page_icon="📊",
        layout="centered",
        initial_sidebar_state="expanded",
    )
    st.title("💬 Chat with your CSV")

    with st.expander("Check state"):
        st.write(st.session_state)


def initialize_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "conversation" not in st.session_state:
        st.session_state.conversation = None
    if "csv_processed" not in st.session_state:
        st.session_state.csv_processed = None
    if "persist_directory" not in st.session_state:
        st.session_state.persist_directory = None
    if "model" not in st.session_state:
        st.session_state.model = "gemini-flash-latest"


# ---------------------- Model setup ----------------------
@st.cache_resource
def get_chat_model(model_name: str):
    return ChatGoogleGenerativeAI(
        api_key=os.getenv("GOOGLE_API_KEY"),
        model=model_name,
        streaming=True
    )


@st.cache_resource
def get_embeddings():
    return GoogleGenerativeAIEmbeddings(
        model="models/text-embedding-004"
    )


# ---------------------- CSV Processing ----------------------
def process_csv(csv_file):
    temp_file_path = save_temp_csv(csv_file)
    documents = load_csv(temp_file_path)
    chunks = split_documents(documents)
    persist_directory = create_chroma_persist_directory()
    vectorstore = create_vectorstore(chunks, persist_directory)
    os.unlink(temp_file_path)
    return vectorstore


def save_temp_csv(csv_file):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as temp_file:
        temp_file.write(csv_file.getvalue())
        return temp_file.name


def load_csv(tmp_file_path):
    loader = CSVLoader(file_path=tmp_file_path)
    return loader.load()


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    return splitter.split_documents(documents)


def create_chroma_persist_directory():
    persist_directory = "csv_chroma"
    st.session_state.persist_directory = persist_directory
    return persist_directory


def create_vectorstore(chunks, persist_directory):
    embedding_model = get_embeddings()
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=persist_directory
    )
    vectorstore.persist()
    return vectorstore


# ---------------------- Chat Interface ----------------------
def initialize_conversation(vectorstore, chat_model):
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True
    )

    return ConversationalRetrievalChain.from_llm(
        llm=chat_model,
        retriever=vectorstore.as_retriever(search_kwargs={"k": 2}),
        memory=memory,
        verbose=True
    )


def display_chat_messages():
    for msg in st.session_state.messages:
        if isinstance(msg, HumanMessage):
            with st.chat_message("user"):
                st.write(msg.content)
        elif isinstance(msg, AIMessage):
            with st.chat_message("assistant"):
                st.write(msg.content)
        elif isinstance(msg, SystemMessage):
            with st.chat_message("system"):
                st.write(msg.content)


def handle_user_input(conversation):
    if prompt := st.chat_input("Ask a question about your CSV"):
        st.session_state.messages.append(
            HumanMessage(content=prompt)
        )

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):
            placeholder = st.empty()
            try:
                response = conversation({"question": prompt})
                answer = response.get("answer", "No answer found.")
            except Exception as e:
                answer = f"Error: {e}"

            placeholder.write(answer)
            st.session_state.messages.append(
                AIMessage(content=answer)
            )


# ---------------------- Sidebar ----------------------
def handle_sidebar():
    selected_model = st.sidebar.selectbox(
        "Select Model",
        ("gemini-flash-latest", "gemini-flash-lite-latest", "gemini-flash-2.5"),
        index=0
    )
    st.session_state.model = selected_model

    st.sidebar.divider()
    if st.sidebar.button("Clear Chat"):
        clear_chat()
    if st.sidebar.button("Clear Cache"):
        clear_cache()

    st.sidebar.divider()
    st.sidebar.write(f"Selected Model: {selected_model}")
    return selected_model


def clear_chat():
    st.session_state.messages = []
    st.session_state.conversation = None
    cleanup_chroma_db()
    st.rerun()


def clear_cache():
    st.cache_resource.clear()
    st.cache_data.clear()


def cleanup_chroma_db():
    persist_directory = st.session_state.get("persist_directory")
    if persist_directory and os.path.exists(persist_directory):
        shutil.rmtree(persist_directory, ignore_errors=True)


# ---------------------- CSV File Handler ----------------------
def handle_csv_upload(csv_file, chat_model):
    if st.session_state.csv_processed != csv_file.name:
        with st.spinner("Processing CSV..."):
            cleanup_chroma_db()
            vectorstore = process_csv(csv_file)
            st.session_state.conversation = initialize_conversation(
                vectorstore, chat_model
            )
            st.session_state.csv_processed = csv_file.name
            st.session_state.messages = []
            st.success("CSV processed successfully!")


# ---------------------- Main ----------------------
def main():
    configure_page()
    initialize_session_state()

    selected_model = handle_sidebar()
    chat_model = get_chat_model(selected_model)

    csv_file = st.file_uploader("Upload a CSV file", type=["csv"])
    if csv_file:
        handle_csv_upload(csv_file, chat_model)

    if st.session_state.conversation:
        display_chat_messages()
        handle_user_input(st.session_state.conversation)


if __name__ == "__main__":
    main()
