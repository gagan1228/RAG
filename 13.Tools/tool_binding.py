from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash",api_key="AIzaSyCY-CxjvZcBDX07tgobjhHJLNIJp45d1Zw" )#1st prompt
@tool
def add(a:int, b:int)->int:
    """Adds two numbers"""
    return a+b
llm_with_tools=model.bind_tools([add])
results=llm_with_tools.invoke("can you add 3 with 14?")
print(results)