# from langchain_community.document_loaders import CSVLoader

# loader = CSVLoader(file_path='iris.csv')

# docs = loader.load()

# print(len(docs))
# print(docs[0])
# print(docs[0].metadata)
# print(docs[0].page_content)


from langchain_community.document_loaders import WebBaseLoader
from langchain_community.document_loaders import TextLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import CSVLoader
from dotenv import load_dotenv

load_dotenv()

loader = CSVLoader(file_path='titanic.csv')

docs = loader.load()

model = ChatGoogleGenerativeAI(model='gemini-flash-latest')

parser = StrOutputParser()

prompt = PromptTemplate(
    template='Answer the following question - \n {question} from the following text - \n {text}',
    input_variables=['question', 'text']
)


chain = prompt | model | parser

result = chain.invoke({'question': 'How many unique value exist in Sex column with pie plot?', 'text': docs})

print(result)