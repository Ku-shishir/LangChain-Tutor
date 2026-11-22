from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel, RunnableBranch, RunnableLambda  # execute multiple chains in parallel
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel,Field
from typing import Literal
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-flash-latest')

parser = StrOutputParser()

class Feedback(BaseModel):

    sentiment: Literal['positive','negative'] = Field(description='Give the sentiment of the feedback')

parser2 = PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(
    template='Classify the sentiment of the following feedback text into positive or negative \n {feedback}\n {format_instructions}',
    input_variables=['feedback'],
    partial_variables={'format_instructions':parser2.get_format_instructions()}
)


classifier_chain = prompt1 | model | parser2

# result = classifier_chain.invoke({'feedback':'This is the terrible smartphone'}).sentiment
# print(result)

prompt2 = PromptTemplate(
    template='write an appropriate response to this positive feedback \n {feedback}',
    input_variables=['feedback']
)   

prompt3 = PromptTemplate(
    template='write an appropriate response to this negative feedback \n {feedback}',
    input_variables=['feedback']
)

positive_chain = prompt2 | model | parser
negative_chain = prompt3 | model | parser

# inside RunnableBranch we have to pass tuple
branch_chain = RunnableBranch(
    (lambda x:x.sentiment == 'positive', positive_chain),
    (lambda x:x.sentiment == 'negative', negative_chain),
    RunnableLambda(lambda x: "could not find sentiment")    
)

chain = classifier_chain | branch_chain

result = chain.invoke({'feedback':'This is the terrible smartphone'})
print(result) 

chain.get_graph().print_ascii()