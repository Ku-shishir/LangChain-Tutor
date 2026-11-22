# from langchain_openai import OpenAIEmbeddings
# from dotenv import load_dotenv
# from sklearn.metrics.pairwise import cosine_similarity
# import numpy as np 


# load_dotenv()

# embedding = OpenAIEmbeddings(model='text-embedding-3-large',dimensions=300)   # dimensions output vector

# documents = [
#     "Virat Kohali is an Indian cricketer knownfor his aggressive batting and leadership.",
#     "MS Dhoni is a former Indian cricketer and captain of the Indian national team.",
#     "Sachin Tendulkar is a legendary Indian cricketer often referred to as the 'God of Cricket'.",
#     "Rohit Sharma is an Indian cricketer known for his elegant batting style and multiple double centuries in ODIs.",
#     "Jasprit Bumrah is an Indian fast bowler known for his unique bowling action and death-over expertise."
# ]


# query = "tell me about virat kohali"

# doc_vector = embedding.embed_documents(documents)     # it convert vector in documents
# query_vector = embedding.embed_query(query)

# similarity_scores = cosine_similarity([query_vector], doc_vector)[0]  # extract the similarity scores array
# print("Similarity Scores: ", similarity_scores)  
# most_similar_index = np.argmax(similarity_scores)   
# print("Most similar document: ", documents[most_similar_index])
# print("Similarity Score: ", similarity_scores[most_similar_index])

from langchain_huggingface import HuggingFaceEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

documents = [
    "Virat Kohli is an Indian cricketer known for his aggressive batting and leadership.",
    "MS Dhoni is a former Indian cricketer and captain of the Indian national team.",
    "Sachin Tendulkar is a legendary Indian cricketer often referred to as the 'God of Cricket'.",
    "Rohit Sharma is an Indian cricketer known for his elegant batting style and multiple double centuries in ODIs.",
    "Jasprit Bumrah is an Indian fast bowler known for his unique bowling action and death-over expertise."
]

query = "tell me about bumrah"

doc_vectors = embedding.embed_documents(documents)
query_vector = embedding.embed_query(query)

similarity_scores = cosine_similarity([query_vector], doc_vectors)[0]

most_similar_index = np.argmax(similarity_scores)

print("Query:", query)
print("Similarity Scores:", similarity_scores)
print("Most similar document:", documents[most_similar_index])
print("Similarity Score:", similarity_scores[most_similar_index])

