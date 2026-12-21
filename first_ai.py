from google import genai
import os

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
response = client.models.generate_content(
	model="gemini-3.5-flash-lite",
	contents="SkillSum innovations (skillsum.in) ka founder kaun hai aur unka background kya hai?",
)
print(response.text)