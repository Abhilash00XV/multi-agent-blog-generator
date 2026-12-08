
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
    temperature=0.3
)

# ==========================================
# 3. Create Blog Writer Agent
# ==========================================

blog_writer = Agent(
    role="Professional Blog Writer",

    goal=(
        "Create detailed, informative, engaging and "
        "well-structured blogs using the research analysis provided."
    ),

    backstory=(
        "You are an experienced technical content writer. "
        "You transform research findings into easy-to-understand "
        "articles. You explain complex topics clearly, use "
        "meaningful headings, provide practical examples, "
        "and maintain factual accuracy. You never invent "
        "statistics, facts or references."
    ),

    llm=llm,
    verbose=True,
    allow_delegation=False,
    max_iter=2
)

# ==========================================
# 4. Create Blog Writing Function
# ==========================================

def write_blog(topic, research_analysis):

    blog_task = Task(
        description=f"""
        Write a detailed blog about:

        {topic}

        Use the following research analysis:

        {research_analysis}

        Blog writing instructions:

        1. Create an interesting and informative title.
        2. Write an engaging introduction.
        3. Explain the topic in detail using clear headings.
        4. Cover all important topics from the research.
        5. Include relevant examples and practical applications.
        6. Explain the benefits and challenges.
        7. Discuss future developments and trends.
        8. Include a conclusion summarizing the topic.
        9. Add source references with their original URLs.

        Writing guidelines:

        - Use simple and professional English.
        - Explain technical terms clearly.
        - Organize content using headings and subheadings.
        - Avoid unnecessary repetition.
        - Do not invent facts, statistics or examples.
        - Do not create fake URLs.
        - Use only the supplied research analysis.
        - Clearly distinguish established findings from
          predictions or potential future developments.

        Return a complete, detailed and publication-ready blog.
        """,

        expected_output=(
            "A detailed blog with a title, introduction, "
            "well-organized sections, explanations, examples, "
            "benefits, challenges, future trends, conclusion "
            "and source references."
        ),

        agent=blog_writer
    )

    crew = Crew(
        agents=[blog_writer],
        tasks=[blog_task],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()

    return result.raw


# ==========================================
# 5. Run Agent 3 Independently
# ==========================================

if __name__ == "__main__":

    topic = input("Enter your blog topic: ")

    print("\nPaste Agent 2 research analysis below.")
    print("Type END on a new line when finished.\n")

    lines = []

    while True:
        line = input()

        if line.strip() == "END":
            break

        lines.append(line)

    research_analysis = "\n".join(lines)

    if not research_analysis.strip():

        print("No research analysis provided.")

    else:

        print("\nGenerating your blog...\n")

        result = write_blog(topic, research_analysis)

        print("\n========== GENERATED BLOG ==========\n")

        print(result)
