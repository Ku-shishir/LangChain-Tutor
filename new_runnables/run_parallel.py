from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel
from dotenv import load_dotenv

load_dotenv()

# we can also take two model to work on RunnableParallel, nothing will happen
model = ChatGoogleGenerativeAI(model='gemini-flash-latest')

parser = StrOutputParser()


prompt1 = PromptTemplate(
    template='Generate a tweet about {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Generate a LinkedIn post about {topic}',
    input_variables=['topic']
)

parallel_chain = RunnableParallel({
    'tweet': RunnableSequence(prompt1, model, parser),
    'LinkedIn': RunnableSequence(prompt2, model, parser)
})

result = parallel_chain.invoke({'topic':'AI'})
print(result)     # Two output show inside the one dictionary
print(result['tweet'])
print(result['LinkedIn'])

parallel_chain.get_graph().print_ascii()