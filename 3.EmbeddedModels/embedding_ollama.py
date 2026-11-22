from langchain_ollama import OllamaEmbeddings

# This now works because the model is pulled locally
embeddings = OllamaEmbeddings(
    model="embeddinggemma"
)

vector = embeddings.embed_query("Ollama embeddings on Windows")
print(len(vector)) 