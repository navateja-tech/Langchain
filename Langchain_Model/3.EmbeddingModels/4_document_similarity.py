from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-large",dimensions=300)

documents = [
    "Virat Kohli is an Indian cricketer and former captain of the Indian national team.",
    "Rohit Sharma is an Indian cricketer and the current captain of the Indian national team.",
    "MS Dhoni is a former Indian cricketer and captain of the Indian national team.",
    "Sachin Tendulkar is a former Indian cricketer and one of the greatest batsmen of all time.",
    "Jasprit Bumrah is an Indian cricketer and one of the best fast bowlers in the world.",
]

query = "Who is the current captain of the Indian national cricket team?"
doc_embeddings = embeddings.embed_documents(documents)
query_embedding = embeddings.embed_query(query)

similarities = sorted(enumerate(cosine_similarity([query_embedding], doc_embeddings)[0]), key=lambda x: x[1], reverse=True)

index, similarity = similarities[0]

print(f"Query: {query}")
print(f"Most similar document: {documents[index]}")
print(f"Similarity score: {similarity}")
