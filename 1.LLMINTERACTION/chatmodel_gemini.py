from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash",api_key="AIzaSyA8F0zbEXh6mbYJlCyvfpV_WBjWqqcZZyE" )
prompt="What is the capital city of USA?"
result=model.invoke(prompt)
print(result.content) 