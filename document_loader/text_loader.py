from langchain_community.document_loaders import TextLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-flash-latest')

parser = StrOutputParser()

prompt = PromptTemplate(
    template='write a summary for the following poem - \n {poem}',
    input_variables=['poem']
)


loader = TextLoader('cricket.txt', encoding='utf-8')

docs = loader.load()

# print(docs)

# print(type(docs))   # <class 'list'>

# print(len(docs))    # 1

# print(docs[0]) 

# print(type(docs[0]))    # <class 'langchain_core.documents.base.Document'>

# print(docs[0].page_content)

# print(docs[0].metadata)     # {'source': 'cricket.txt'}

chain = prompt | model | parser

result = chain.invoke({'poem':docs[0].page_content})

print(result)