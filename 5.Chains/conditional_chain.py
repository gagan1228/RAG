from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser, StrOutputParser
from langchain_classic.schema.runnable import RunnableBranch, RunnableLambda
from pydantic import BaseModel , Field
from typing import Literal
load_dotenv()
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash",api_key="AIzaSyCY-CxjvZcBDX07tgobjhHJLNIJp45d1Zw" )#1st prompt
parser=StrOutputParser()
class Feedback(BaseModel):
    sentiment:Literal['positive','negative']=Field(description="The sentiment of the feedback provided")
parser2=PydanticOutputParser(pydantic_object=Feedback)
prompt1=PromptTemplate(template="Classify the sentiment of the following feedback text into positive or negative {feedback} and provide the response in following format: {response_format} ",
                       input_variables=["feedback"],
                       partial_variables={"response_format":parser2.get_format_instructions()})
classifier_chain=prompt1 | model | parser2
prompt2=PromptTemplate(template="Write an appropriate response to this negative feedback {feedback}",
                       input_variables=["feedback"]) 
prompt3=PromptTemplate(template="write an appropriate response to this negative feedback {feedback}",
                       input_variables=["feedback"])
branch_chain = RunnableBranch(
    # Condition 1: If sentiment is positive
    (lambda x: x.sentiment == "positive", prompt2 | model | parser),
    
    # Condition 2: If sentiment is negative
    (lambda x: x.sentiment == "negative", prompt3 | model | parser),
    
    # FIX: The default branch must be a standalone Runnable (no tuple)
    (prompt3 | model | parser)  # This is the "else" case
)
chain=classifier_chain | branch_chain
result=chain.invoke({"feedback":"The phone is actually horrible. the UI is stuck "})
print(result)