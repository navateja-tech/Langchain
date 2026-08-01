from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(r'Langchain_document_loaders\dl-curriculum.pdf')

docs = loader.lazy_load()

for doc in docs:
    print(doc.page_content)

# print(len(docs))

# print(docs[0].page_content)

# print(docs[0].metadata)