# ------------> Not Working (Demo) <-------------
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv

load_dotenv()

# Load the document
loader = TextLoader(docs.txt)
documents = loader.load()

# Split the text into smaller chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
docs= text_splitter.split_documents(documents)    # Split the documents into smaller chunks

# convert text into embeddings & store in FAISS vector store
vectorstore = FAISS.from_documents(docs, GoogleGenerativeAIEmbeddings())

# create a retriever (fetches the most relevant documents)
retriever = vectorstore.as_retriever()

# Manually Retrieve Relevant Documents
query = "What are the kry takeaways from the document?"
retrieved_docs = retriever.get_relevant_documents(query)

# combine Retrieved Text into a single Prompt
retrieved_text = "\n".join([doc.page_content for doc in retrieved_docs])

# Initialize the LLM
llm = ChatGoogleGenerativeAI(model_name="gemini-flash-latest", temperature=0.7)

# Manually pass retrieved text to llm
prompt = f"Based on the following text, answer the question: {query}\n\n{retrieved_text}"
answer = llm.invoke(prompt)

# Print the answer
print("Answer:", answer)