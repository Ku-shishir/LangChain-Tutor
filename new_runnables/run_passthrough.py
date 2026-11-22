from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel,RunnablePassthrough
from dotenv import load_dotenv

load_dotenv()

# we can also take two model to work on RunnableParallel, nothing will happen
model = ChatGoogleGenerativeAI(model='gemini-flash-latest')

parser = StrOutputParser()

# passthrough = RunnablePassthrough()
# print(passthrough.invoke(2))   # 2
# print(passthrough.invoke({'name':'shishir'}))   # {'name':'shishir'}

prompt1 = PromptTemplate(
    template='write a joke about {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='explain the following joke -  {text}',
    input_variables=['text']
)


joke_gen_chain = RunnableSequence(prompt1, model, parser)

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'explanation': RunnableSequence(prompt2, model, parser)
})

final_chain = RunnableSequence(joke_gen_chain, parallel_chain)

result = final_chain.invoke({'topic':'cricket'})

print(result)
# print(result['joke'])
# print(result['explanation'])

final_chain.get_graph().print_ascii()