from langchain_core.prompts import PromptTemplate

template = PromptTemplate(
    template="""
    You are a helpful assistant that translates {input_language} to {output_language}.    
    Translate the following text: {text}
    """,
    input_variables=["input_language", "output_language", "text"],
    validation_template=True
)

template.save('template.json')