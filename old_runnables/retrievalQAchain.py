# ------------> Not Working (Demo) <-------------
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_classic.chains import RetrievalQA
from dotenv import load_dotenv

load_dotenv()

# Load the document
loader = TextLoader(docs.txt)     # Ensure docs.txt exists in the same directory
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

# Initialize the LLM
llm = ChatGoogleGenerativeAI(model_name="gemini-flash-latest", temperature=0.7)

# Create a RetrievalQAChain
qa_chain = RetrievalQA.from_chain_type(llm=llm,retriever=retriever)

# Ask a question
query = "What are the takeaways from the documents?"
answer = qa_chain.run(query)

# Print the answer
print("Answer:", answer)

