
import asyncio
import edge_tts
import re
import os


def clean_blog_text(text):
    text = re.sub(r'#{1,6}\s*', '', text)
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    text = re.sub(r'\*(.*?)\*', r'\1', text)
    text = re.sub(r'`(.*?)`', r'\1', text)
    text = re.sub(r'\[(.*?)\]\(.*?\)', r'\1', text)

    return text.strip()


async def generate_audio(blog_text, output_file):

    voice = "en-US-AriaNeural"

    communicate = edge_tts.Communicate(
        text=blog_text,
        voice=voice
    )

    await communicate.save(output_file)

    print("Audio generated successfully!")
    print("Saved:", output_file)


def blog_to_audio(blog_text, output_file):

    if not blog_text or not blog_text.strip():
        raise ValueError("Blog content is empty!")

    os.makedirs(
        os.path.dirname(output_file) or ".",
        exist_ok=True
    )

    clean_text = clean_blog_text(blog_text)

    asyncio.run(
        generate_audio(clean_text, output_file)
    )

    return output_file
