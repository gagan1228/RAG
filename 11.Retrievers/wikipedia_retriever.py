from langchain_community.retrievers import WikipediaRetriever
r=WikipediaRetriever(top_k_results=2,lang="en")
query="Who is the top scorer of IPL?"
docs=r.invoke(query)
print(len(docs))
print(docs)
for i,doc in enumerate(docs):
    print(f"----result:{i+1}")
    print("content:",doc.page_content)