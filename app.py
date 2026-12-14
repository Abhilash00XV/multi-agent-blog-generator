
import streamlit as st
import os
from datetime import datetime

from agent1 import collect_data
from agent2 import analyze_research
from agent3 import write_blog
from agent4 import blog_to_audio


st.set_page_config(
    page_title="AI Blog Generator",
    page_icon="🎧",
    layout="wide"
)

st.title("🎧 AI Multi-Agent Blog Generator")

st.write(
    "Generate blogs using multiple AI agents "
    "and listen to them with AI voice narration."
)

topic = st.text_input(
    "Enter your blog topic",
    placeholder="e.g. Generative AI in Healthcare"
)

if st.button("Generate Blog", type="primary"):

    if not topic.strip():
        st.warning("Please enter a blog topic.")

    else:

        try:
            with st.spinner("Agent 1: Collecting information..."):
                collected_data = collect_data(topic)

            with st.spinner("Agent 2: Filtering information..."):
                research_analysis = analyze_research(
                    topic, collected_data
                )

            with st.spinner("Agent 3: Generating blog..."):
                generated_blog = write_blog(
                    topic, research_analysis
                )

            os.makedirs("generated_blogs", exist_ok=True)
            os.makedirs("generated_audio", exist_ok=True)

            timestamp = datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )

            blog_path = f"generated_blogs/blog_{timestamp}.md"
            audio_path = f"generated_audio/blog_{timestamp}.mp3"

            with open(blog_path, "w", encoding="utf-8") as file:
                file.write(str(generated_blog))

            with st.spinner("Agent 4: Generating voice narration..."):
                blog_to_audio(
                    str(generated_blog),
                    audio_path
                )

            st.session_state["blog"] = str(generated_blog)
            st.session_state["audio_path"] = audio_path
            st.session_state["blog_path"] = blog_path

            st.success("Blog and audio generated successfully!")

        except Exception as e:
            st.error(f"Generation failed: {e}")


# Display generated blog
if "blog" in st.session_state:

    st.divider()
    st.subheader("📖 Generated Blog")

    st.markdown(st.session_state["blog"])

    st.download_button(
        "Download Blog",
        data=st.session_state["blog"],
        file_name="generated_blog.md",
        mime="text/markdown"
    )

    st.divider()
    st.subheader("🎧 Listen to Your Blog")

    audio_path = st.session_state["audio_path"]

    if os.path.exists(audio_path):

        with open(audio_path, "rb") as audio_file:
            audio_bytes = audio_file.read()

        st.audio(audio_bytes, format="audio/mp3")

        st.download_button(
            "Download MP3",
            data=audio_bytes,
            file_name="generated_blog.mp3",
            mime="audio/mpeg"
        )
