import os
from dotenv import load_dotenv

load_dotenv()

groq_key = os.getenv("GROQ_API_KEY")
serper_key = os.getenv("SERPER_API_KEY")

print("Groq API:", "Loaded" if groq_key else "Missing")
print("Serper API:", "Loaded" if serper_key else "Missing")