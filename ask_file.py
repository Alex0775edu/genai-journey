from google import genai
import os

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
with open("about_me.txt", "r", encoding="utf-8") as f:
    context = f.read()
    
sawaal = "mere project kaun se hain aur main kya seekh raha hu?"
prompt = f"Sirf neeche di gayi information ke aadhar pe jawab do. Agar jawab isme nahi hai to likho:ye information nahi hai.\n\nInformation:\n{context}\n\nSawaal: {sawaal}"
response = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
print(response.text)