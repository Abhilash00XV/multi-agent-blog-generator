
import os
from dotenv import load_dotenv
from litellm import completion

load_dotenv()

response = completion(
    model="groq/openai/gpt-oss-120b",
    api_key=os.getenv("GROQ_API_KEY"),
    messages=[
        {
            "role": "user",
            "content": "Explain Artificial Intelligence in two sentences."
        }
    ],
    temperature=0.1
)

print(response.choices[0].message.content)
