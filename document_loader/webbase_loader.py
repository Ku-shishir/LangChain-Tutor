from langchain_community.document_loaders import WebBaseLoader
from langchain_community.document_loaders import TextLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-flash-latest')

parser = StrOutputParser()

prompt = PromptTemplate(
    template='Answer the following question - \n {question} from the following text - \n {text}',
    input_variables=['question', 'text']
)

url = 'https://www.amazon.in/Samsung-Smartphone-Whitesilver-Snapdragon-ProVisual/dp/B0DSKL9MQ8/ref=sr_1_1_sspa?crid=3BPQGJGJNAWLG&dib=eyJ2IjoiMSJ9.r_TI8AGveG_ujkfVq7Z7znnSWJYKxgMrogBS15hhwXGVonXQlyzE96DtDfGPall5qEO_tg9obaFsxeFMgIOAwWHzcMWALiLosvA5Lt3vnufGbXGjV1SzBkTcj7GNECV88N2LeW38nbglAcFtGmw5mimOuyfUASrgU-VAPdXLzJXc1XAVPjSuA6WigkMizwujzlD8i8wcc-v4MKHj2S2b21mlNQQ1_pqkSINCc1-Q4Nw.9nhzlD01MLyRCMdgH1cMYIJLJ6iz-CWsb8N8cBWDo-s&dib_tag=se&keywords=samsung%2Bs24%2Bultra%2B5g%2Bmobile&qid=1767108626&sprefix=%2Caps%2C690&sr=8-1-spons&aref=0CAvaaAtJW&sp_csd=d2lkZ2V0TmFtZT1zcF9hdGY&th=1'


loader = WebBaseLoader(url)     # Here we can send multiple url in list

docs = loader.load()

# print(docs)
# print(len(docs))     # 1
# print(docs[0])  

chain = prompt | model | parser

result = chain.invoke({'question': 'What is the price of the Samsung S24 Ultra 5G mobile?', 'text': docs[0].page_content})

print(result)



