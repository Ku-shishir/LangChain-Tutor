import os
import shutil
import tempfile
import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_classic.memory import ConversationBufferMemory
from langchain_classic.chains import ConversationalRetrievalChain

load_dotenv()

# ---------------------- App Confugration ----------------------
def configure_page():
    """ Configure the streamlit page settings for thr chat app. """
    st.set_page_config(
        page_title="PDF Chat App",
        page_icon="🤖",
        layout="centered",
        initial_sidebar_state="expanded",
    )
    st.title("💬 Chat with your PDF")
    with st.expander("Check state"):
        st.write(st.session_state)



def initialize_session_state():
    """ Initialize the session state variable for the chat app. """
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "conversation" not in st.session_state:
        st.session_state.conversation = None
    if "pdf_processed" not in st.session_state:
        st.session_state.pdf_processed = None
    if "persist_directory" not in st.session_state:
        st.session_state.persist_directory = None
    if "model" not in st.session_state:
        st.session_state.model = "gemini-flash-latest"


# ---------------------- Model setup ----------------------
@st.cache_resource
def get_chat_model(model_name: str):
    """ Get the chat model based on the selected model name. """
    return ChatGoogleGenerativeAI(
        api_key=os.getenv("GOOGLE_API_KEY"),
        model=model_name,
        streaming=True
    )


@st.cache_resource
def get_embeddings():
    """ Get the embeddings based on the selected model name. """
    return GoogleGenerativeAIEmbeddings(model="models/text-embedding-004")

# ---------------------- PDF Processing ----------------------
def process_pdf(pdf_path):
    """ Get the embedings model for processing the PDF file. """
    temp_file_path = save_temp_pdf(pdf_path)
    documents = load_pdf(temp_file_path)
    chunks = split_pdf(documents)
    persist_directory = create_chroma_persist_directory()
    vectorstore = create_vectorstore(chunks, persist_directory)
    os.unlink(temp_file_path)
    return vectorstore


def save_temp_pdf(pdf_file):
    """ Save the uploaded PDF file to a temporary location. """
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
        temp_file.write(pdf_file.getvalue())
        return temp_file.name


def load_pdf(tmp_file_path):
    """ Load the PDF file using the PyPDFLoader. and return the documents. """
    loader = PyPDFLoader(tmp_file_path)
    return loader.load()


def split_pdf(documents):
    """ Split the documents into chunks using the RecursiveCharacterTextSplitter. """
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    return text_splitter.split_documents(documents)


def create_chroma_persist_directory():
    """ Create a persistent directory for the Chroma vector store. """
    persist_directory = "db_chroma"
    st.session_state.persist_directory = persist_directory
    return persist_directory


def create_vectorstore(chunks, persist_directory):
    """ Create the vectorstore using the Chroma. """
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
    """ Display the chat messages in the chat interface """
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True
    )
    conversation = ConversationalRetrievalChain.from_llm(
        llm=chat_model,
        retriever=vectorstore.as_retriever(search_kwargs={"k":2}),
        memory=memory,
        verbose=True
    )
    return conversation



def display_chat_messages():
    """ Display the chat messages in the chat interface """
    for message in st.session_state.messages:
        if isinstance(message, HumanMessage):
            with st.chat_message("user"):
                st.write(message.content)
        elif isinstance(message, AIMessage):
            with st.chat_message("assistant"):
                st.write(message.content)
        elif isinstance(message, SystemMessage):
            with st.chat_message("system"):
                st.write(message.content)



def handle_user_input(conversation):
    """ Handle the user input and display the chat messages """
    if prompt := st.chat_input("Ask a question about your PDF"):
        user_message = HumanMessage(content=prompt)
        st.session_state.messages.append(user_message)

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            
            try:
                response = conversation({"question": prompt})
                answer = response.get("answer", "I'm not sure how to respon this")
            except Exception as e:
                answer = f"Error: {e}"
            
            message_placeholder.write(answer)
            assistant_message = AIMessage(content=answer)
            st.session_state.messages.append(assistant_message)
            


# ---------------------- Sidebar functions ----------------------
def handle_sidebar():
    """ Handle the sidebar interaction and return the selected model name. """
    selected_model = st.sidebar.selectbox(
        "Select Model",
        ("gemini-flash-latest", "gemini-flash-lite-latest", "gemini-flash-2.5"),
        index=0
    )

    # store selection in session state
    st.session_state.model = selected_model

    st.sidebar.divider()
    if st.sidebar.button("Clear Chat"):
        clear_chat()
    if st.sidebar.button("Clear Cache"):
        clear_cache()

    st.sidebar.divider()
    st.sidebar.markdown("### Model Information")
    st.sidebar.write(f"Selected Model: {selected_model}")

    return selected_model


def clear_chat():
    """ Clear the chat history and reset the conversation state. """
    st.session_state.messages = []
    st.session_state.conversation = None
    cleanup_chroma_db()
    st.rerun()


def clear_cache():
    """ Clear the streamli cache to reset the application state. """
    st.cache_resource.clear()
    st.cache_data.clear()


def cleanup_chroma_db():
    """ Cleanup the chroma database to reset the application state. """
    persist_directory = st.session_state.get("persist_directory")

    if persist_directory and os.path.exists(persist_directory):
        try:
            shutil.rmtree(persist_directory)
        except Exception as e:
            st.error(f"Error cleaning up Chroma DB: {e}")


# ---------------------- PDF File Handler ----------------------
def handle_pdf_upload(pdf_file, chat_model):
    """ Handle the PDF upload and process the PDF to intialize the chat conversation. """
    if st.session_state.pdf_processed != pdf_file.name:
        with st.spinner("Processing PDF..."):
            cleanup_chroma_db()
            vectorstore = process_pdf(pdf_file)
            st.session_state.conversation = initialize_conversation(vectorstore, chat_model)
            st.session_state.pdf_processed = pdf_file.name
            st.session_state.messages = []
            st.success("PDF processed successfully!")



# ---------------------- Main Application ----------------------
def main():
    configure_page()
    initialize_session_state()

    selected_model = handle_sidebar()
    chat_model = get_chat_model(selected_model)

    pdf_file = st.file_uploader("Upload a PDF file", type=["pdf"])
    if pdf_file:
        handle_pdf_upload(pdf_file, chat_model)
    if st.session_state.conversation:
        display_chat_messages()   
        handle_user_input(st.session_state.conversation)
    

if __name__ == "__main__":
    main()

