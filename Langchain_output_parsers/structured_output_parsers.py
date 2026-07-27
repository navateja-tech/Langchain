from langchain_huggingface import HuggingFaceEndpoint,ChatHuggingFace
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain.output_parsers import StructuredOutputParser, ResponseSchema


llm = HuggingFaceEndpoint(
    repo_id = "google/gemma-2-2b-it",
    task = "text_generation"

)

model = ChatHuggingFace(llm=llm)

schema = [
    ResponseSchema(name = 'fact_1', description = "Fact 1 about the topic "),
    ResponseSchema(name = 'fact_1', description = "Fact 2 about the topic "),
    ResponseSchema(name = 'fact_1', description = "Fact 3 about the topic ")
]

parser = StructuredOutputParser.from_response_schemas(schema)

template1 = PromptTemplate(
    template = "Give me 3 facts about the {topic} \n  {format_instruction}",
    input_variables=['topic'],
    partial_variables = {'format_instruction':parser.get_format_instructions()}
)


# prompt = template1.invoke({'topic':'black hole'})

# result = model.invoke(prompt)

# final_result = parser.parse(result.content)

chain = template1 | model | parser

final_result = chain.invoke({'topic':'black hole'})

print(final_result)


