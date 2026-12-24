from google import genai
import os
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
r = client.models.embed_content(model="gemini-embedding-001", contents=["test"])
print("type:", type(r))
print("fields:",[a for a in dir(r) if not a.startswith("_")])
print("raw:", r)