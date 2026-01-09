from langchain_classic.tools import StructuredTool
from pydantic import BaseModel, Field

class MultiplyInput(BaseModel):
    a:int=Field(description="The 1st number to multiply")
    b:int=Field(description="The second number to multiply")

def multiply_fnc(a:int,b:int)-> int:
    return a*b

multiply_tool=StructuredTool.from_function(
    func=multiply_fnc,
    name="multiply",
    description="Multiply 2 numbers",
    args_schema=MultiplyInput
)
result=multiply_tool.invoke({"a":3,"b":9})
print(result)