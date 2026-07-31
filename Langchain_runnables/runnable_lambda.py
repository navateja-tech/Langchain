from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough,RunnableLambda
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt1 = PromptTemplate(
    template = 'Write a joke about {topic}',
    input_variables=['topic']
)


model = ChatOpenAI()

parser = StrOutputParser()

def word_count(text):

    return len(text.split())


joke_chain = RunnableSequence(prompt1, model, parser)

parallel_chain = RunnableParallel({
    'joke':RunnablePassthrough(),
    'word_count':RunnableLambda(word_count)
})

chain = RunnableSequence(joke_chain,parallel_chain)

print(chain.invoke({'topic':'cricket'}))

