from langchain_ollama import ChatOllama, OllamaEmbeddings

model = ChatOllama(
    model="llama3.2"
)

result = model.invoke("Do you know puri jagannath tample?") 
print(result.content)
