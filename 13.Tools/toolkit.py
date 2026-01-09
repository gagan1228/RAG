from langchain_core.tools import tool

@tool
def add(a: int, b: int) -> int:
    """Adds two integers together."""
    return a + b

@tool
def mul(a: int, b: int) -> int:
    """Multiplies two integers together."""
    return a * b

@tool 
def sub(a: int, b: int) -> int:
    """Subtracts the second integer from the first."""
    return a - b

class MathToolKit:
    def get_tools(self):
        return [add, mul, sub]

toolkit = MathToolKit()
tools = toolkit.get_tools()

for tl in tools:
    print(f"{tl.name} --> {tl.description}")
