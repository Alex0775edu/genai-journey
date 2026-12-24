from google import genai 
import os, re, math
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

with open("about_me.txt", "r", encoding="utf-8") as f:
    text = f.read()

#chunking fix: heading ke sath uska content sath rakho 

parts = re.split(r"\n(?=#{2,3} )", text)
chunks = [c.strip() for c in parts if c.strip()]
print("chunks:", len(chunks))

def embed(texts):
    r = client.models.embed_content(model="gemini-embedding-001", contents=texts)
    out = [list(e.values) for e in r.embeddings]
    if not out:
        print("DEBUG khaali response:", r)
        raise
    RuntimeError("embedding khali aya")
    return out
def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb)
sawaal = "main kya seekh raha hu?"
qv = embed([sawaal])[0]
cvs = embed(chunks)

scored = sorted(zip(chunks, cvs), key=lambda p: cosine(qv, p[1]), reverse=True)

for c, v in scored:
    print("first chunk type:", type(chunks[0]))
    print(round(cosine(qv, v), 3), "|", str(c)[:50].replace("\n", " "))
    
top = [c for c, v in scored[:2]]
context = "\n\n".join(top)
prompt = f"Sirf neeche di gayi information ke aadhar pe jawab do. Agar jawab isme nahi hai to likho:ye information nahi hai.\n\nInformation:\n{context}\n\nSawaal: {sawaal}"
r = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
print("---jawab---")
print(r.text)