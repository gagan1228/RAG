from langchain_community.document_loaders import PyPDFLoader
loader=PyPDFLoader('pdf_name.pdf') #copy your pdf path
docs=loader.load()
print(docs)