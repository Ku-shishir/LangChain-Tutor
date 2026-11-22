from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-flash-latest')

parser = JsonOutputParser()

template = PromptTemplate(
    template='Give me 5 facts about {topic} \n {format_instruction}',
    input_variables=['topic'],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)

# prompt = template.format()
# # print(prompt)

# result = model.invoke(prompt)
# # print(result)

# final_result = parser.parse(result.content)

# print(final_result)
# print(type(final_result))


# -----------> using chain <-----------
chain = template | model | parser

result = chain.invoke(input={'topic':'black hole'})     # because we have no output
print(result)