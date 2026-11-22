# ------------> use API <------------
from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
# when i use api then we have to use HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()
llm = HuggingFaceEndpoint(
    repo_id="HuggingFaceH4/zephyr-7b-beta",
    task="text-generation",
    max_new_tokens=10,
    temperature=0.1,
)
model = ChatHuggingFace(llm=llm)
result = model.invoke("What is the capital of India, give answer in 1 word?")
print(result.content)


# ------------> print token <------------   
# from dotenv import load_dotenv
# import os

# load_dotenv()
# print(os.getenv("HUGGINGFACEHUB_API_TOKEN"))


# ------------> download local machine <------------
# from langchain_huggingface import ChatHuggingFace,HuggingFacePipeline
# import os
# # when i download any model we have to use HuggingFacePipeline

# #(optional)  when i download this model all file are go to D:/ drive because bydefault C:/ drive which i have already full
# #os.environ['HF_HOME'] = 'D:/huggingface_cache'

# llm = HuggingFacePipeline.from_model_id(
#     model_id='TinyLlama/TinyLlama-1.1B-Chat-v1.0',
#     task='text-generation',
#     pipeline_kwargs=dict(
#         temperature=0.5,
#         max_new_tokens=100
#     )
# )
# model = ChatHuggingFace(llm=llm)
# result = model.invoke("What is capital of india?")
# print(result.content)