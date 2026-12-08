
import os
from dotenv import load_dotenv
from crewai_tools import SerperDevTool

load_dotenv()

search_tool = SerperDevTool(
    n_results=5
)

results = search_tool.run(
    search_query="Latest developments in Generative AI"
)

print("\n========== SEARCH RESULTS ==========\n")
print(results)
