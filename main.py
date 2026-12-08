
from datetime import datetime
from agent1 import collect_data
from agent2 import analyze_research
from agent3 import write_blog


def main():

    print("\n===================================")
    print("       MULTI-AGENT BLOG GENERATOR")
    print("===================================\n")

    topic = input("Enter your research topic: ").strip()

    if not topic:
        print("Please enter a valid topic.")
        return

    # AGENT 1: Collect internet sources
    print("\n[AGENT 1] Collecting internet sources...\n")

    collected_data = collect_data(topic)

    print("\n[AGENT 1] Data collection completed!")

    # AGENT 2: Analyze collected research
    print("\n[AGENT 2] Analyzing collected information...\n")

    research_analysis = analyze_research(
        topic,
        collected_data
    )

    print("\n[AGENT 2] Research analysis completed!")

    # AGENT 3: Generate the blog
    print("\n[AGENT 3] Generating your blog...\n")

    generated_blog = write_blog(
        topic,
        research_analysis
    )
    # Save generated blog
    filename = f"blog_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"

    with open(filename, "w", encoding="utf-8") as file:
        file.write(generated_blog)

    print(f"\nBlog successfully saved as: {filename}")
    print("\n===================================")
    print("          GENERATED BLOG")
    print("===================================\n")

    print(generated_blog)

    print("\n===================================")
    print("       PIPELINE COMPLETED")
    print("===================================")


if __name__ == "__main__":
    main()
