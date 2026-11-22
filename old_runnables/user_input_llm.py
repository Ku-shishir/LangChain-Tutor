# -------------> Not Run (Demo)<--------------
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model = 'gemini-flash-latest')

prompt = PromptTemplate(
    template="Suggest a catchy blog title about {topic}.",
    input_variables=["topic"]
)

# define input
topic = input('Enter a topic')

# Format the prompt manually using PromptTemplate
formatted_prompt = prompt.format(topic=topic)

# call the model directly
blog_title = model.predict(formatted_prompt)

# print the output
print("Generate Blog Title:", blog_title)