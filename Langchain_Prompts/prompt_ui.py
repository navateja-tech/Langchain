from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate,load_prompt
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.header("Translater")

model = ChatOpenAI(model='gpt-3.5-turbo-instruct')


text = st.text_input("Enter text to translate:")

input_language = st.selectbox("Select input language:", ["English", "Spanish", "French", "German"])

output_language = st.selectbox("Select output language:", ["English", "Spanish", "French", "German"])




# template = PromptTemplate(
#     template="""
#     You are a helpful assistant that translates {input_language} to {output_language}.    
#     Translate the following text: {text}
#     """,
#     input_variables=["input_language", "output_language", "text"],
#     validation=True
# )

template = load_prompt('template.json')



prompt = template.invoke({
    "input_language": input_language,
    "output_language": output_language,
    "text": text

})

if st.button('Translate'):
    result = model.invoke(prompt)
    st.write(result.content)


