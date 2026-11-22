from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-flash-latest')

prompt = PromptTemplate(
    template="Generate 5 intersting facts about {topic}",
    input_variables=["topic"]
)

parser = StrOutputParser()

chain = prompt | model | parser           # " | " = langchain expression language 

result = chain.invoke({"topic":"cricket"})
print(result)

chain.get_graph().print_ascii()              # pip install grandalf