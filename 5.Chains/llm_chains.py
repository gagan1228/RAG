from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import LLMChain
load_dotenv()
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash",api_key="AIzaSyCY-CxjvZcBDX07tgobjhHJLNIJp45d1Zw" )#1st prompt
prompt=PromptTemplate(template="Suggest a catchy blogn title about {topic}",
                      input_variables=['topic'])
chain=LLMChain(llm=model,prompt=prompt)
topic="3I Atlas Interstellar Object"
response=chain.invoke({"topic":topic})
print(response)