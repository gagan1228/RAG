from langchain_core.tools import tool
from langchain_core.messages import ToolMessage,HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.tools import InjectedToolArg
from typing import Annotated
load_dotenv()
@tool
def get_conversion_rate(base_currency:str,target_currency:str)->float:
    """Return the real time currency conversion rate from base currency to target currency using some API"""
    conversion_rate=140.3
    return conversion_rate
@tool
def convert(base_currency_value:float,conversion_rate:Annotated[float,InjectedToolArg])->float: #Arguments marked with InjectedToolArg are excluded from the tool schema sent to the language model. The LLM will only see and provide values for the other arguments in your function. It will not even know conversion_rate exists
    """Converts a base currency value into target currency value using conversion rate"""
    return base_currency_value*conversion_rate
llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash",api_key="AIzaSyCY-CxjvZcBDX07tgobjhHJLNIJp45d1Zw" )#1st prompt
llm_with_tools=llm.bind_tools([get_conversion_rate,convert])
query="What is the conversation factor between USD and NPR and based o it, can you convert 10 USD to NPR?"
messages=[HumanMessage(content=query)]
ai_msg=llm_with_tools.invoke(messages)
messages.append(ai_msg)
while ai_msg.content=="" and ai_msg.tool_calls:
    tool_messages=[]
    for tool_call in ai_msg.tool_calls:
        tool_name=tool_call['name']
        tool_id=tool_call['id']
        tool_args=tool_call['args']
        print(f"Executing tool:{tool_name} with args:{tool_args}")
        if tool_name=="get_conversion_rate":
            rate=get_conversion_rate.invoke(tool_args)
            tool_output=str(rate)
            conversion_rate=rate
        elif tool_name=="convert":
            if 'conversion_rate' not in tool_args:
                if 'conversion_rate' not in locals() or conversion_rate is None:
                    raise ValueError("Conversion rate is required but is not found")
                tool_args['conversion_rate']=conversion_rate
            converted_value=convert.invoke(tool_args)
            tool_output=str(converted_value)
        else:
            tool_output=f"Unknown tool: {tool_name}"
        tool_msg=ToolMessage(content=tool_output,tool_call_id=tool_id)
        tool_messages.append(tool_msg)
    messages.extend(tool_messages)
    ai_msg=llm_with_tools.invoke(messages)
    messages.append(ai_msg)
result=messages[-1]
print(result.content)