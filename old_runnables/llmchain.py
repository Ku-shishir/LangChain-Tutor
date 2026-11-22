# -------------> Not Working  (Demo)<--------------
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import LLMChain
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model = 'gemini-flash-latest')

prompt = PromptTemplate(
    template="Suggest a catchy blog title about {topic}.",
    input_variables=["topic"]
)

# Create an LLMChain
chain = LLMChain(llm=model,prompt=prompt)

# Run the chain with a specific topic
topic = input("Enter a topic: ")
output = chain.run(topic)

print("Generated Blog Title:", output)