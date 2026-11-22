from langchain_openai import OpenAIEmbeddings
# we use Embedding , to convert text to vector which have contextual meaning(semantic meaning search) to understand machine
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model='text-embedding-3-large',dimensions=32)   # dimensions output vector

documents = [
    "Delhi is the capital of India",
    "Kolkata is the capital of West Bengal",
    "Paris is the capital of France"
]

result = embedding.embed_documents(documents)     # it convert vector in documents
print(str(result))