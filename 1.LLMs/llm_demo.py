from langchain_openai import OpenAI    # it is integratation package between langchain and openai
from dotenv import load_dotenv         # it load secret file in current environment

load_dotenv()
llm = OpenAI(model='gpt-3.5-turbo-instruct')

result = llm.invoke("What is the capital of india")        # it communicate the model
print(result)

