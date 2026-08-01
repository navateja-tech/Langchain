from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

loader = TextLoader("Langchain_document_loaders/cricket.txt",encoding = 'utf-8')

docs = loader.load()

model = ChatOpenAI()

prompt = PromptTemplate(
    template = 'write summary about the following poem - {poem}',
    input_variables=['poem']
)

parser = StrOutputParser()

chain = prompt | model | parser

print(chain.invoke({'poem':docs[0].page_content}))


# print(docs)

print(len(docs))

print(docs[0].page_content)