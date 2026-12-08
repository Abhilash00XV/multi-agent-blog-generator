
import os
from dotenv import load_dotenv

from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import SerperDevTool

# Load environment variables
load_dotenv()

# Configure Groq LLM
llm = LLM(
    model="groq/openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.1
)

# Configure Serper search tool
search_tool = SerperDevTool(
    n_results=5
)

# Create Agent 1
data_collector = Agent(
    role="Internet Data Collector",

    goal=(
        "Search the internet for the given topic "
        "and collect 10 relevant sources with their URLs."
    ),

    backstory=(
        "You are an internet research assistant. "
        "You collect useful information from relevant sources. "
        "You provide source titles, website names, URLs "
        "and short descriptions. "
        "You do not write blogs or perform deep analysis."
    ),

    tools=[search_tool],
    llm=llm,
    verbose=True,
    allow_delegation=False,
    max_iter=2
)


# Create collection task
def collect_data(topic):

    research_task = Task(
        description=f"""
        Search the internet for: {topic}

        Collect 5 relevant sources.

        For each source provide:
        - Title
        - Website
        - URL
        - Short description

        Use actual search results.
        Do not invent URLs.
        Do not write a blog.
        Return concise, structured results.
        """,

        expected_output=(
            "Five relevant sources with titles, URLs "
            "and short descriptions."
        ),


        agent=data_collector
    )

    crew = Crew(
        agents=[data_collector],
        tasks=[research_task],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()

    return result.raw


# Run Agent 1 independently
if __name__ == "__main__":

    topic = input("Enter your research topic: ")

    print("\nCollecting internet sources...\n")

    result = collect_data(topic)

    print("\n========== COLLECTED RESEARCH ==========\n")
    print(result)
