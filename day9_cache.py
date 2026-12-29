"""Day 9 - poora LLM answer cache karo, sirf embeddings nahi.

Same sawaal dobara poochne pe model ko dobara call nahi jaata: answer disk pe
rehta hai, key = hash(model + prompt + temperature).
"""

import hashlib
import json
import os
import time

from google import genai

MODEL = "gemini-2.5-flash"
CACHE_FILE = "answers_cache.json"
TTL_SECONDS = 60 * 60 * 24        # 24 ghante ke baad answer purana maana jayega

client = genai.Client()           # GEMINI_API_KEY environment variable se aata hai


def cache_key(prompt, temperature):
    """Model + prompt + temperature teeno same ho, tabhi answer same maan sakte hain."""
    raw = f"{MODEL}|{temperature}|{prompt}"
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def load_cache():
    if not os.path.exists(CACHE_FILE):
        return {}
    with open(CACHE_FILE, encoding="utf-8") as f:
        return json.load(f)


def save_cache(cache):
    with open(CACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False, indent=2)


def ask(prompt, temperature=0.0, cacheable=True):
    """Pehle cache dekho, miss ho to model call karo aur answer save karo.

    Returns (answer, milliseconds, cache_hit?).
    """
    started = time.perf_counter()
    key = cache_key(prompt, temperature)
    cache = load_cache()
    entry = cache.get(key)

    if cacheable and entry and time.time() - entry["stored_at"] < TTL_SECONDS:
        ms = (time.perf_counter() - started) * 1000
        print(f"HIT   {ms:7.1f} ms  {prompt}")
        return entry["answer"], ms, True

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={"temperature": temperature},
    )
    answer = response.text.strip()
    ms = (time.perf_counter() - started) * 1000
    print(f"MISS  {ms:7.1f} ms  {prompt}")

    if cacheable:
        cache[key] = {
            "answer": answer,
            "stored_at": time.time(),
            "model": MODEL,
            "temperature": temperature,
            "prompt": prompt,
        }
        save_cache(cache)

    return answer, ms, False


def main():
    question = "RAG kya hai? Do line me batao."

    first, miss_ms, _ = ask(question)
    print("answer:", first[:100])

    second, hit_ms, was_hit = ask(question)
    print("same answer:", first == second, "| dusri call cache se aayi:", was_hit)

    # Thoda alag prompt = alag key = MISS. (Exercise 1)
    ask(question + " Ek chhota example bhi do.")

    saved_ms = miss_ms - hit_ms
    print()
    print(f"miss: {miss_ms:.0f} ms | hit: {hit_ms:.0f} ms | "
          f"har repeat pe bacha: {saved_ms:.0f} ms ({saved_ms / 1000:.2f} s)")


if __name__ == "__main__":
    main()
