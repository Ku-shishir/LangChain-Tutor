from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

load_dotenv()

print("KEY:", os.getenv("GOOGLE_API_KEY"))  # MUST print key
# Using gemini-flash-latest to avoid quota issues with newer preview models
model = ChatGoogleGenerativeAI(model='gemini-flash-lite-latest')
result = model.invoke("What is the capital of India?")
print(result.content)