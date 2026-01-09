from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_classic.output_parsers import StructuredOutputParser,ResponseSchema
from langchain_classic.output_parsers import OutputFixingParser
load_dotenv()
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash",api_key="AIzaSyA8F0zbEXh6mbYJlCyvfpV_WBjWqqcZZyE" )#1st prompt
schema=[ResponseSchema(name="fact1",description="first face about black hole"),
        ResponseSchema(name="fact2",description="second fact about black hole"),
        ResponseSchema(name="fact3",description="third fact about black hole")]
parser=StructuredOutputParser.from_response_schemas(schema)
safe_parser=OutputFixingParser.from_llm(llm=model,parser=parser)
template=PromptTemplate(
    template="""give me 3 facts about {topic}. Return only valid json instruction that follows this format\n
    {response_format}""",
    input_variables=['topic'],
    partial_variables={"response_format":parser.get_format_instructions()}
)
chain=template| model | parser #prompt will be genetated in template then passed to model and then to parser
result=chain.invoke({"topic":"Black Hole"})
print(result)