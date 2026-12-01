from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import os

load_dotenv()


# We use Zephyr because TinyLlama is not currently available on the free Serverless API
llm = HuggingFaceEndpoint(
    repo_id="HuggingFaceH4/zephyr-7b-beta",
    task="text-generation",
    max_new_tokens=10,
    temperature=0.1,
)

model = ChatHuggingFace(llm=llm)
result = model.invoke("What is the capital of India , give answer in 1 word?")
print(result.content)

