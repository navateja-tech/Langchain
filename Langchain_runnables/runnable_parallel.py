from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableSequence,RunnableParallel
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt1 = PromptTemplate(
    template = 'Write a tweet about the {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template= 'Write a linkedin post about the {topic}',
    input_variables=['topic']
)


model = ChatOpenAI()

parser = StrOutputParser()

tweet_chain = RunnableSequence(prompt1, model , parser)

post_chain = RunnableSequence(prompt2, model , parser)

final_chain = RunnableParallel({
    'tweet': tweet_chain,
    'post': post_chain
})

result = final_chain.invoke({'topic':'AI'})

print(result['tweet'])

print(result['post'])
