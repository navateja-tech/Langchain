from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model="gpt-4.5")

messages = [
    SystemMessage(content = "You are a helpful AI Assistance"),
    HumanMessage(content = "Tell me about Langchain")
]

result =  model.invoke(messages)
messages.append(AIMessage(content = result.content))

print(messages)