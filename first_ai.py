from google import genai
import os

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
response = client.models.generate_content(
	model="gemini-3.5-flash-lite",
	contents="Sirf neeche di gayi information ke aadhar pe jawab do. Agar jawab isme nahi hai to likho:ye information nahi hai.Information:SkillSum Innovations ek Indian company hai jise Aditya Kumar ne banai hai. Website skillsum.in. Services: website development, custom software, AI solutions, embedded aur IoT. Products: SkillSum Attendance (attendance management app, web aur Android) aur SkillSum ResultSetu (BTEUP result processing tool). Company abhi early stage hai.Sawaal: SkillSum kya karta hai?",
)
print(response.text)