from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

documents = [
    "What is the capital of India?",
    "What is the capital of France?"
    "What is the capital of Germany?"
]

result = embeddings.embed_documents(documents)  

print(str(result))