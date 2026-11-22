from langchain_openai import OpenAIEmbeddings
# we use Embedding , to convert text to vector which have contextual meaning to understand machine
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model='text-embedding-3-large',dimensions=32)   # dimensions output vector

result = embedding.embed_query("Delhi is the capital of India")
print(str(result))