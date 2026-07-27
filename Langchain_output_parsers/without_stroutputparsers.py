from langchain_huggingface import HuggingFaceEndpoint,ChatHuggingFace
from langchain_core.prompts import PromptTemplate

llm = HuggingFaceEndpoint(
    repo_id = "google/gemma-2-2b-it",
    task = "text_generation"

)

model = ChatHuggingFace(llm=llm)

template1 = PromptTemplate(
    template = "Write a detailed report on {topic}",
    input_variables=['topic']
)


template2 = PromptTemplate(
    template = "Write a 5 lines summary on this {text}",
    input_variables=['text']
)

prompt1 = template1.invoke({'topic':'Black hole'})

result = model.invoke(prompt1)

prompt2 = template2.invoke({'text':result.content})

result = model.invoke(prompt2)

print(result)

print(result.content)


