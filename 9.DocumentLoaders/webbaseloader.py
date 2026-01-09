from langchain_community.document_loaders import WebBaseLoader
url="https://www.livelaw.in/top-stories/supreme-court-kuldeep-singh-sengar-bail-stayed-unnao-rape-case-516319"
loader=WebBaseLoader(url)
docs=loader.load()
print(docs)