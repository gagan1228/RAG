from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_community.document_loaders import TextLoader
from langchain_classic.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_classic.chains import RetrievalQA
load_dotenv()
#Step 1: Load the credentials
loader=TextLoader("C:/Users/Gagan/Desktop/langooo/docs.txt")
documents=loader.load()
#Step 2 : Split the text into smaller chunks
text_splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
# In Retrieval-Augmented Generation, chunking is the practice of breaking large documents into smaller pieces so an AI can find and retrieve specific facts more accurately.
docs=text_splitter.split_documents(documents)
#Step 3 : convert text embeddings and store in FAISS
embeddings=GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001",api_key="AIzaSyCY-CxjvZcBDX07tgobjhHJLNIJp45d1Zw")
vectorstore=FAISS.from_documents(docs,embeddings)
#Step 4 : Create a retriever fetches relevant documents
retriever=vectorstore.as_retriever()
#Step 5 : Initialize a model
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash",api_key="AIzaSyCY-CxjvZcBDX07tgobjhHJLNIJp45d1Zw" )#1st prompt
#Step 6 : Create a Retrieval QA chain
chain=RetrievalQA.from_chain_type(llm=model,retriever=retriever)
#Step 7 manually query the model and retrieve relevant documents
query="What are the key takeaways from the document?"
response=chain.invoke(query)
print(response)



