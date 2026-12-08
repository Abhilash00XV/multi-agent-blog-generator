
import os
from dotenv import load_dotenv

from crewai import Agent, Task, Crew, Process, LLM

# ==========================================
# 1. Load environment variables
# ==========================================

load_dotenv()

# ==========================================
# 2. Configure Groq LLM
# ==========================================

llm = LLM(
    model="groq/openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.1
)

# ==========================================
# 3. Create Research Analyst Agent
# ==========================================

research_analyst = Agent(
    role="Research Analyst",

    goal=(
        "Analyze collected internet sources, identify important "
        "information, and organize research into meaningful topics."
    ),

    backstory=(
        "You are an experienced research analyst. "
        "You examine information collected from different websites, "
        "identify relevant findings, remove duplicate information, "
        "and organize research clearly. "
        "You do not write the final blog."
    ),

    llm=llm,
    verbose=True,
    allow_delegation=False,
    max_iter=2
)

# ==========================================
# 4. Create Research Analysis Function
# ==========================================

def analyze_research(topic, collected_data):

    research_task = Task(
        description=f"""
        Research Topic: {topic}

        Analyze the following collected internet research:

        {collected_data}

        Your responsibilities:

        1. Identify the most relevant information.
        2. Remove duplicate or irrelevant findings.
        3. Group related information into meaningful topics.
        4. Extract important facts and key insights.
        5. Identify useful examples and applications.
        6. Identify research gaps or missing information.
        7. Keep the original source URLs wherever relevant.

        Important instructions:

        - Use only the information provided.
        - Do not invent facts or statistics.
        - Do not create fake source URLs.
        - Do not write a blog.
        - Organize the analysis using clear headings.
        - Mention when information is insufficient.

        Return a structured research analysis.
        """,

        expected_output=(
            "A structured research analysis containing "
            "main topics, important findings, examples, "
            "source URLs, and research gaps."
        ),

        agent=research_analyst
    )

    crew = Crew(
        agents=[research_analyst],
        tasks=[research_task],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()

    return result.raw


# ==========================================
# 5. Run Agent 2 Independently
# ==========================================

if __name__ == "__main__":

    topic = input("Enter your research topic: ")

    print("\nPaste Agent 1 research output below.")
    print("Type END on a new line when finished.\n")

    lines = []

    while True:
        line = input()

        if line.strip() == "END":
            break

        lines.append(line)

    collected_data = "\n".join(lines)

    if not collected_data.strip():
        print("No research data provided.")
    else:

        print("\nAnalyzing collected research...\n")

        result = analyze_research(topic, collected_data)

        print("\n========== RESEARCH ANALYSIS ==========\n")

        print(result)
