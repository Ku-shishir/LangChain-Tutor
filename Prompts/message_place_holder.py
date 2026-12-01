from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage

# chat template
chat_template = ChatPromptTemplate([
    ('system','You are a helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')
])

# load chat history
chat_history = []
with open('chat_history.txt') as f:
    for line in f:
        if line.strip():
            chat_history.append(eval(line.strip()))

print(chat_history)


# create prompt
prompt = chat_template.invoke({'chat_history':chat_history,'query':'what is my refund'})
print(prompt)

