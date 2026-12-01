import os
import shutil
import tempfile
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage
from langchain_community.document_loaders import (
    PyPDFLoader,
    WebBaseLoader,
    CSVLoader
)
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings
)
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import (
    ChatOllama,
    OllamaEmbeddings
)
from langchain_community.vectorstores import Chroma
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationalRetrievalChain

# -------------------- ENV --------------------
load_dotenv()

# -------------------- STYLING --------------------
st.set_page_config(
    page_title="OmniRAG Assistant",
    page_icon="🧠",
    layout="wide",
)

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif;
    }

    /* Main Container Styling */
    .stApp {
        background: radial-gradient(circle at top left, #1e1e2f, #121212);
        color: #e0e0e0;
    }

    /* Sidebar Glassmorphism */
    section[data-testid="stSidebar"] {
        background-color: rgba(255, 255, 255, 0.05) !important;
        backdrop-filter: blur(10px);
        border-right: 1px solid rgba(255, 255, 255, 0.1);
    }

    /* Header Styling */
    .stTitle {
        font-weight: 600;
        background: linear-gradient(90deg, #ff8a00, #e52e71);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem !important;
        margin-bottom: 0px !important;
    }

    /* Chat Message Styling */
    div[data-testid="stChatMessage"] {
        border-radius: 15px;
        padding: 15px;
        margin-bottom: 10px;
        border: 1px solid rgba(255, 255, 255, 0.05);
    }

    div[data-testid="stChatMessage"][data-test-role="user"] {
        background-color: rgba(255, 255, 255, 0.05);
    }

    div[data-testid="stChatMessage"][data-test-role="assistant"] {
        background-color: rgba(255, 138, 0, 0.05);
        border-left: 4px solid #ff8a00;
    }

    /* Input Box */
    .stChatInputContainer {
        border-top: 1px solid rgba(255, 255, 255, 0.1);
        padding-top: 20px;
    }

    /* Bot/User Icons */
    .st-emotion-cache-1c7n2ka {
        border-radius: 10px;
    }

    /* Button Styling */
    .stButton>button {
        border-radius: 20px;
        border: none;
        background: linear-gradient(90deg, #ff8a00, #e52e71);
        color: white;
        font-weight: 600;
        transition: all 0.3s ease;
        width: 100%;
    }

    .stButton>button:hover {
        transform: scale(1.02);
        box-shadow: 0 4px 15px rgba(229, 46, 113, 0.4);
    }

    /* Divider */
    hr {
        border-color: rgba(255, 255, 255, 0.1);
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🧠 OmniRAG")
st.markdown("<p style='font-size: 1.2rem; opacity: 0.8;'>Unified Knowledge Assistant – Chat with PDFs, CSVs, and Webpages</p>", unsafe_allow_html=True)

# -------------------- SESSION STATE --------------------
def init_state():
    defaults = {
        "messages": [],
        "conversation": None,
        "source_id": None,
        "persist_directory": None
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

# -------------------- MODELS --------------------
@st.cache_resource
def get_chat_model():
    return ChatOllama(
        model="llama3.2",
        streaming=False
    )

@st.cache_resource
def get_embeddings():
    # Use HuggingFace local embeddings (Fast, No Quota, High Quality)
    return HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2",
        model_kwargs={'device': 'cpu'} # Use 'cuda' if you have a GPU
    )

# -------------------- VECTORSTORE --------------------
def create_vectorstore(docs, persist_dir):
    embeddings = get_embeddings()
    # Add status message for progress
    status = st.empty()
    status.info("✨ Generating local embeddings (using HuggingFace - no quota limits)...")
    
    # Check if directory exists and clean it
    if os.path.exists(persist_dir):
        try:
            shutil.rmtree(persist_dir)
        except Exception:
            # If we can't delete it, use a subfolder to avoid locks
            persist_dir = os.path.join(persist_dir, tempfile.gettempprefix())
            
    vectordb = Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        persist_directory=persist_dir
    )
    status.empty()
    return vectordb, persist_dir

# -------------------- LOADERS --------------------
@st.cache_data
def load_pdf(file_content):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as f:
        f.write(file_content)
        path = f.name
    loader = PyPDFLoader(path)
    docs = loader.load()
    os.unlink(path)
    return docs

@st.cache_data
def load_csv(file_content):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as f:
        f.write(file_content)
        path = f.name
    loader = CSVLoader(path)
    docs = loader.load()
    os.unlink(path)
    return docs

@st.cache_data
def load_website(url):
    loader = WebBaseLoader(url)
    return loader.load()

# -------------------- TEXT SPLIT --------------------
def split_docs(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800, # Slightly smaller for better relevance
        chunk_overlap=100
    )
    return splitter.split_documents(docs)

# -------------------- CONVERSATION --------------------
def build_conversation(vectordb):
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True
    )

    # Use a faster model if possible, but stay with user's choice
    llm = get_chat_model()
    
    return ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vectordb.as_retriever(search_kwargs={"k": 3}),
        memory=memory,
        verbose=False
    )

# -------------------- CLEAN DB --------------------
def cleanup_db():
    d = st.session_state.persist_directory
    if d and os.path.exists(d):
        shutil.rmtree(d)

# -------------------- SIDEBAR --------------------
with st.sidebar:
    st.header("📂 Select Source")

    source_type = st.radio(
        "Choose Knowledge Source",
        ["PDF", "CSV", "Website"]
    )

    st.divider()
    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []
        st.session_state.conversation = None
        st.session_state.source_id = None
        cleanup_db()
        st.rerun()

# -------------------- SOURCE INPUT --------------------
docs = None
source_id = None

if source_type == "PDF":
    file = st.file_uploader("Upload PDF", type=["pdf"])
    if file:
        source_id = file.name
        if st.session_state.source_id != source_id:
            docs = load_pdf(file.getvalue())

elif source_type == "CSV":
    file = st.file_uploader("Upload CSV", type=["csv"])
    if file:
        source_id = file.name
        if st.session_state.source_id != source_id:
            docs = load_csv(file.getvalue())

elif source_type == "Website":
    url = st.text_input("Enter Website URL")
    if url:
        source_id = url
        if st.session_state.source_id != source_id:
            docs = load_website(url)

# -------------------- PROCESS SOURCE --------------------
if source_id and st.session_state.source_id != source_id:
    with st.status(f"🚀 Processing {source_type}...", expanded=True) as status:
        try:
            # 1. Loading
            status.write("📂 Reading source data...")
            current_docs = None
            if source_type == "PDF" and file:
                current_docs = load_pdf(file.getvalue())
            elif source_type == "CSV" and file:
                current_docs = load_csv(file.getvalue())
            elif source_type == "Website" and url:
                current_docs = load_website(url)
            
            if current_docs:
                status.write("✂️ Splitting text into chunks...")
                chunks = split_docs(current_docs)
                
                status.write("🧠 Generating embeddings & Vector DB...")
                persist_dir = f"db_{source_type.lower()}"
                
                # create_vectorstore now returns (vectordb, actual_dir)
                vectordb, actual_persist_dir = create_vectorstore(chunks, persist_dir)
                
                status.write("🔗 Finalizing conversation chain...")
                st.session_state.conversation = build_conversation(vectordb)
                st.session_state.source_id = source_id
                st.session_state.persist_directory = actual_persist_dir
                st.session_state.messages = []
                
                status.update(label=f"✅ {source_type} Loaded Successfully!", state="complete", expanded=False)
                st.rerun() # Refresh to clear any stale UI states
            else:
                status.update(label="❌ Failed to load documents.", state="error")
                st.session_state.source_id = None
        except Exception as e:
            status.update(label=f"❌ Error: {str(e)}", state="error")
            st.session_state.source_id = None
            st.error(f"Error Details: {e}")

# -------------------- CHAT UI --------------------
def display_messages():
    for msg in st.session_state.messages:
        role = "user" if isinstance(msg, HumanMessage) else "assistant"
        with st.chat_message(role):
            st.write(msg.content)

display_messages()

if st.session_state.conversation:
    if prompt := st.chat_input("Ask your question about your data..."):
        st.session_state.messages.append(HumanMessage(content=prompt))

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = st.session_state.conversation({"question": prompt})
                answer = response["answer"].lstrip("🤖✨\n ")
                st.write(answer)

        st.session_state.messages.append(AIMessage(content=answer))
else:
    st.info("👈 Please select a knowledge source and upload data in the sidebar to start chatting!", icon="ℹ️")
