from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough,RunnableLambda,RunnableBranch
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt1 = PromptTemplate(
    template = 'write a detailed report about this {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template = 'Summarize the following topic - {text}',
    input_variables=['text']
)


model = ChatOpenAI()

parser = StrOutputParser()

joke_chain = RunnableSequence(prompt1, model, parser)

branch_chain = RunnableBranch(
    (lambda x : len(x.split())>300, RunnableSequence(RunnableLambda(lambda x: {"text": x}),prompt2, model, parser)),
    RunnablePassthrough()
)

chain = RunnableSequence(joke_chain,branch_chain)

print(chain.invoke({'topic':'cricket'}))

