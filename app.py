
import os
import streamlit as st
from datetime import datetime

from agent1 import collect_data
from agent2 import analyze_research
from agent3 import write_blog


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Research & Blog Generator",
    page_icon="🤖",
    layout="wide"
)


# ---------------- SESSION STATE ----------------

if "generated_blog" not in st.session_state:
    st.session_state.generated_blog = ""

if "blog_filename" not in st.session_state:
    st.session_state.blog_filename = ""


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("🤖 AI Blog Studio")

    st.write("Multi-Agent Research & Blog Generator")

    st.divider()

    st.subheader("Agent Workflow")

    st.markdown("""
    1. 🔍 **Agent 1:** Data Collector

    2. 🧠 **Agent 2:** Research Analyst

    3. ✍️ **Agent 3:** Blog Writer
    """)

    st.divider()

    st.caption("Powered by CrewAI, Groq, Serper and Streamlit")


# ---------------- MAIN INTERFACE ----------------

st.title("AI Research & Blog Generator")

st.write(
    "Enter a topic and let three AI agents "
    "research, analyze and generate a detailed blog."
)

st.divider()

topic = st.text_input(
    "Enter your research topic",
    placeholder="Example: Generative AI in Healthcare"
)

generate_button = st.button(
    "🚀 Generate Blog",
    type="primary",
    use_container_width=True
)


# ---------------- GENERATE BLOG ----------------

if generate_button:

    if not topic.strip():
        st.warning("Please enter a research topic.")

    else:

        st.session_state.generated_blog = ""
        st.session_state.blog_filename = ""

        progress = st.progress(0)

        try:
            with st.status(
                "Starting your multi-agent workflow...",
                expanded=True
            ) as status:

                # AGENT 1
                st.write("🔍 Agent 1: Collecting internet sources...")

                collected_data = collect_data(topic)

                progress.progress(33)

                st.write("✅ Agent 1 completed!")

                # AGENT 2
                st.write("🧠 Agent 2: Analyzing collected research...")

                research_analysis = analyze_research(
                    topic,
                    collected_data
                )

                progress.progress(66)

                st.write("✅ Agent 2 completed!")

                # AGENT 3
                st.write("✍️ Agent 3: Generating your blog...")

                generated_blog = write_blog(
                    topic,
                    research_analysis
                )

                progress.progress(100)

                # SAVE BLOG
                os.makedirs("generated_blogs", exist_ok=True)

                filename = (
                    f"blog_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
                )

                filepath = os.path.join(
                    "generated_blogs",
                    filename
                )

                with open(filepath, "w", encoding="utf-8") as file:
                    file.write(generated_blog)

                st.session_state.generated_blog = generated_blog
                st.session_state.blog_filename = filename

                status.update(
                    label="All three agents completed successfully!",
                    state="complete",
                    expanded=False
                )

            st.success("Your blog has been generated successfully!")

        except Exception as e:

            progress.empty()

            st.error("Something went wrong during blog generation.")
            st.exception(e)


# ---------------- DISPLAY GENERATED BLOG ----------------

if st.session_state.generated_blog:

    st.divider()

    st.header("📄 Generated Blog")

    st.caption(
        f"Saved as: {st.session_state.blog_filename}"
    )

    tab1, tab2 = st.tabs(
        ["📖 Blog Preview", "📝 Raw Markdown"]
    )

    with tab1:
        st.markdown(st.session_state.generated_blog)

    with tab2:
        st.code(
            st.session_state.generated_blog,
            language="markdown"
        )

    st.download_button(
        label="⬇️ Download Blog",
        data=st.session_state.generated_blog,
        file_name=st.session_state.blog_filename,
        mime="text/markdown",
        use_container_width=True
    )
