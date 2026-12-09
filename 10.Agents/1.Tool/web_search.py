from langchain_community.tools import DuckDuckGoSearchRun

search_result = DuckDuckGoSearchRun()

result = search_result.invoke("Nvdia news")
print(result)