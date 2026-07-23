from langchain_google_genai import ChatGoogleGenAI
from dotenv import load_dotenv

load_dotenv()

chat_model = ChatGoogleGenAI(model='gemini-1.5-turbo')

result = chat_model.invoke("What is the capital of India?")

print(result.content)