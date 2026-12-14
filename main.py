
import os
from datetime import datetime

from agent1 import collect_data
from agent2 import analyze_research
from agent3 import write_blog
from agent4 import blog_to_audio


def run_pipeline():

    topic = input("Enter blog topic: ")

    # Agent 1: Collect information
    print("\nAgent 1: Collecting information...")
    collected_data = collect_data(topic)

    # Agent 2: Filter and analyze information
    print("\nAgent 2: Analyzing information...")
    research_analysis = analyze_research(
        topic,
        collected_data
    )

    # Agent 3: Generate blog
    print("\nAgent 3: Generating blog...")
    generated_blog = write_blog(
        topic,
        research_analysis
    )

    # Create output folders
    os.makedirs("generated_blogs", exist_ok=True)
    os.makedirs("generated_audio", exist_ok=True)

    # Generate common filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    blog_path = f"generated_blogs/blog_{timestamp}.md"
    audio_path = f"generated_audio/blog_{timestamp}.mp3"

    # Save generated blog
    with open(blog_path, "w", encoding="utf-8") as file:
        file.write(str(generated_blog))

    print("\nBlog saved:", blog_path)

    # Agent 4: Convert blog into speech
    print("\nAgent 4: Reading generated blog...")

    blog_to_audio(
        str(generated_blog),
        audio_path
    )

    print("\nComplete pipeline finished!")
    print("Blog:", blog_path)
    print("Audio:", audio_path)


if __name__ == "__main__":
    run_pipeline()
