from langchain_core.tools import tool
@tool
def multiply(a:int,b:int):
    """Multipy 2 numbers"""
    return a*b

result=multiply.invoke({"a":3,"b":9})
print(result)
print(multiply.name)
print(multiply.description)
print(multiply.args)