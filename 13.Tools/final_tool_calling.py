from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash",api_key="AIzaSyCY-CxjvZcBDX07tgobjhHJLNIJp45d1Zw" )#1st prompt
@tool
def add(a:int,b:int)-> int:
    """Add twwo numbers"""
    return a+b
llm_with_tools=model.bind_tools([add])
user_query="Can you add 10 and 9?"
query=HumanMessage(user_query)
messages=[query]
result=model.invoke(messages)
print(result)