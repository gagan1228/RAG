from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
from dotenv import load_dotenv
load_dotenv()
documents=[Document(page_content="Langchain helps develoeprs build LLM applications"),
           Document(page_content="Chroma is a vector database optimized for LLM based search"),
           Document(page_content="Embeddings convert text into high-dimensional vectors"),
           Document(page_content="OpenAI provides powerful embedding models")]
embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vector_store=Chroma.from_documents(
    documents=documents,
    embedding=embeddings,
    collection_name="sample"
)
retriever=vector_store.as_retriever(search_kwards={"k":2}) #top relevant result
query="What does embeddings do?"
results=retriever.invoke(query)
print(results)