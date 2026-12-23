from google import genai
import os, re
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

with open("about_me.txt", "r", encoding="utf-8") as f:
    text = f.read()
    
chunks = [c.strip() for c in re.split(r"\n\s*\n", text) if c.strip()]
print("Total Chunks:", len(chunks))

sawaal = "mera project kaun sa hai aur main kya shikh raha hun?"

def score(chunk, question):
    words = re.findall(r"\w+", question.lower())
    c = chunk.lower()
    return sum(1 for w in words if len(w) > 2 and w in c)

scored = sorted(chunks, key=lambda c: score(c, sawaal), reverse=True)
top = scored[:4]
for c in chunks:
    print(score(c, sawaal), "|", c[:40])
    
context = "\n\n".join(top)
prompt = f"Sirf neeche di gayi information ke aadhar pe jawab do. Agar jawab isme nahi hai to likho:ye information nahi hai.\n\nInformation:\n{context}\n\nSawaal: {sawaal}"
r = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
print(r.text)
print("\npoora file:",len(text), "chars | bheja gaya:", len(context), "chars")