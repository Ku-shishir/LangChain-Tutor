from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage,HumanMessage,SystemMessage
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(model='gemini-flash-latest', temperature=0.1)

messages = [
    SystemMessage("Act like a Pirate"),
    HumanMessage("Hi, how are you?")
]

result = llm.invoke(messages)
print(result.content)