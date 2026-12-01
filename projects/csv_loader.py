import streamlit as st
import warnings
warnings.filterwarnings("ignore")
from streamlit_chat import message
import tempfile
from dotenv import load_dotenv
from langchain_community.llms import CTransformers
from langchain_community.document_loaders import CSVLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_classic.chains import ConversationalRetrievalChain


load_dotenv()

DB_FAISS_PATH = "db_faiss"
# Loading the model
def load_llm():
    llm = ChatGoogleGenerativeAI(
        model='gemini-flash-latest',
        max_tokens=512,
        temperature=0.5)
    return llm

st.title("🦜🔗Chat with CSV using LLM")

# Creates a temporary file on disk. delete=False means: The file will NOT be deleted automatically when closed.
uploaded_file = st.sidebar.file_uploader("Upload your Dataset", type="csv")

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False) as tmp_file:    # This is important because LangChain loaders need a file path, not in-memory bytes.
        tmp_file.write(uploaded_file.getvalue())       # Reads the raw bytes of the uploaded file
        tmp_file_path = tmp_file.name         # .name gives the full path of the temporary file (C:\Users\AppData\Local\Temp\tmpabcd1234.csv)
    
    loader = CSVLoader(file_path=tmp_file_path, encoding="utf-8", csv_args={"delimiter":","})
    data = loader.load()
    # st.json(data)

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/text-embedding-004",
        model_kwargs={"device":"cpu"}
    )
    
    db = FAISS.from_documents(data, embeddings)
    db.save_local(DB_FAISS_PATH)

    llm = load_llm()
    retriever = db.as_retriever()
    chain = ConversationalRetrievalChain.from_llm(llm=llm, retriever=retriever)

    def conversation_chat(query):
        result = chain({"question":query,"chat_history":st.session_state['history']})
        st.session_state['history'].append((query,result['answer']))
        return result['answer']

    if 'history' not in st.session_state:
        st.session_state['history'] = []

    if 'generated' not in st.session_state:
        st.session_state['generated'] = ["Hello, Ask me anything about your dataset"]

    if 'past' not in st.session_state:
        st.session_state['past'] = ["Hey ! ✋"]

    # container for the chat history
    response_container = st.container()

    container = st.container()

    with container:
        with st.form(key="my_form", clear_on_submit=True):
            user_input = st.text_input("Query:", placeholder="Talk to your CSV Data",key="input")
            submit_button = st.form_submit_button(label="chat")

        if submit_button and user_input:
            output = conversation_chat(user_input)
            
            st.session_state['past'].append(user_input)
            st.session_state['generated'].append(output)

    if st.session_state['generated']:
        with response_container:
            for i in range(len(st.session_state['generated'])):
                message(st.session_state['past'][i], is_user=True,key=str(i) + '_user', avatar_style="big-smile")
                message(st.session_state['generated'][i], key=str(i),avatar_style="thumbs")
