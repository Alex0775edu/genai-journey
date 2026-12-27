from google import genai
import os, re, math, json, time
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"]) 
CACHE = "embeddings.json"

with open("about_me.txt", "r", encoding="utf-8") as f:
    text = f.read()
    
parts = re.split(r"\n(?=#{2,3} )", text)
chunks = [c.strip() for c in parts if c.strip()]
print("chunks:", len(chunks))

def embed(texts):
    r = client.models.embed_content(model="gemini-embedding-001", contents=texts)
    return [list(e.values) for e in r.embeddings]

def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb)

if os.path.exists(CACHE):
    with open(CACHE, "r", encoding="utf-8") as f:
        cache = json.load(f)
else:
    cache = {}
    
if cache.get("chunks") == chunks:
    cvs = cache["vectors"]
    print("cache se load hua-- API call nahi hua")
else:
    t = time.time()
    cvs = embed(chunks)
    print("embed me laga:", round(time.time() - t, 2), "seconds")
    with open(CACHE, "w", encoding="utf-8") as f:
        json.dump({"chunks": chunks, "vectors": cvs}, f)
        print("cache save ho gya")
        
def ask(question,top_k=3):
    qv = embed([question])[0]
    scored = sorted(zip(chunks, cvs), key=lambda p: cosine(qv, p[1]), reverse=True)
    context = "\n\n".join(c for c, v in scored[:top_k])
    prompt = f"sirf necche di gai information ke addhar pr answer do, agar information me answer nahi hai to 'mujhe nahi pata' bol do:\n\n{context}\n\nSawal: {question}"
    return client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt).text


sawaal = "main kis college me padhta hu?"
print(ask(sawaal))
