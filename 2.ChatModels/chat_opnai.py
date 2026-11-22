### ----------> chatopenai model-1 <------------- ###
# from langchain_openai import ChatOpenAI
# from dotenv import load_dotenv
# load_dotenv()
# model = ChatOpenAI(model='gpt-4',temperature=0,max_completion_tokens=10)   # max_completion_tokens=10  means output show only 10 tokens
# result = model.invoke("What is the capital of India?")
# print(result.content)



### ----------> chatopenai model-2 <------------- ###

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
load_dotenv()                  # loads OPENAI_API_KEY from .env
llm = ChatOpenAI(model="gpt-4o-mini")  # recommended
response = llm.invoke("What is the capital of India?")
print(response.content)
