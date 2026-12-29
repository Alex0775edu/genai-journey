# genai-journey

Daily log of my Generative AI learning — one day at a time, code first, notes after.

I'm Aditya Kumar, a Diploma CSE student (Mahamaya Polytechnic, BTE UP, 2027). This repo is my
GenAI track: every day I build one small thing that runs, and commit it here.

## Progress

| Day | Date | What I built | File |
|-----|------|--------------|------|
| 1 | 21 Dec 2026 | First Gemini API call — `google-genai` SDK, model reply on console | `first_ai.py` |
| 2 | 22 Dec 2026 | RAG basics — same question with and without context, then a file-grounded answer | `first_ai.py`, `ask_file.py`, `about_me.txt` |
| 3 | 23 Dec 2026 | RAG part 1 — file split into chunks, keyword scoring picks the top chunks, sent only those to the model. Found two real limits: vocabulary mismatch and bad chunking. | `rag_basic.py` |
| 4 | 24 Dec 2026 | RAG part 2 — embeddings replace word matching. Chunking fixed so a heading stays with its content, then cosine similarity ranks chunks by meaning: the chunk that scored 0 on keyword matching came first at 0.62. | `rag_embed.py`, `test_embed.py` |
| 5 | 25 Dec 2026 | Embeddings cached to disk — the second run makes zero API calls. Also covered chunk-size and top-k tradeoffs, and why generated files stay out of git. | `rag_cache.py`, `.gitignore` |
| 6 | 26 Dec 2026 | The whole retrieval flow moved into one function — `ask(question)` embeds the question, ranks the chunks by cosine similarity and returns the best one. Two questions run through the same function instead of copy-pasted code. | `rag_cache.py` |
| 7 | 27 Dec 2026 | Gemini call inside ask() aur top_k=3 | `rag_cache.py` |
| 8 | 28 Dec 2026 | Revision — Days 1-7: chunking, why keyword retrieval failed on Day 3, what embeddings changed, cosine similarity, and what `top_k` does. | `rag_cache.py` |
| 9 | 29 Dec 2026 | Answer caching — key = hash(model + prompt + temperature), answer stored in a JSON file on disk, HIT/MISS with elapsed ms, TTL expiry. Repeat questions stop costing a model call. | `day9_cache.py`, `.gitignore` |

## Files

- `first_ai.py` — Day 1: minimal Gemini call. Day 2: same file used to test a question with no context vs with inline context.
- `ask_file.py` — Day 2: reads `about_me.txt`, passes it as context, and answers only from that file. If the answer isn't in the file it says `ye information nahi hai`.
- `rag_basic.py` — Day 3: splits about_me.txt into chunks, scores each chunk against the question by word overlap, sends only the top 2-4 chunks. Cuts 1511 chars down to 322 while still answering correctly.
- `rag_embed.py` — Day 4: splits on `##`/`###` headings, embeds each chunk with `gemini-embedding-001`, ranks by cosine similarity, sends the top chunks. Fixes Day 3's vocabulary mismatch.
- `test_embed.py` — Day 4: throwaway probe that printed the embedding response shape, which is how he found `values` and the 3072-number vector.
- `rag_cache.py` — Day 5: same retrieval as Day 4, but the chunk vectors are cached in `embeddings.json`, keyed on the chunk list, so editing about_me.txt rebuilds the cache automatically. `embeddings.json` is gitignored because it is generated. Day 6: the retrieval flow now lives inside one `ask(question)` function, called twice with different questions. Day 7: `ask()` takes `top_k=3`, sends the top 3 chunks to Gemini, and returns a generated answer instead of a chunk.
- `day9_cache.py` — Day 9: caches whole answers, not just embeddings. Key = sha256(model + prompt + temperature), answer + timestamp saved in `answers_cache.json`, so a repeat question prints HIT in under a millisecond instead of a 1-3 second model call. `cacheable=False` for questions that must never be cached, and a TTL so stale answers expire. `answers_cache.json` is gitignored because it is generated.
- `about_me.txt` — the context file used by `ask_file.py`.
- `notes/` — day-wise class notes (added as the course goes).

## Setup

```bash
pip install google-genai
```

Set the API key as an environment variable — never in code, never in the repo.

Linux / macOS:
```bash
export GEMINI_API_KEY=your_key_here
```

Windows PowerShell:
```powershell
$env:GEMINI_API_KEY="your_key_here"
```

Get a key from https://ai.google.dev/gemini-api/docs/api-key

## Run

```bash
python first_ai.py
python ask_file.py
```

## What I'm learning

- How an LLM call actually works (client, model, prompt, response)
- Why the same model gives different answers with and without context
- Hallucination, and how grounding a prompt in a file fixes it
- Next: embeddings, vector search, retrieval over my own documents

## Note

API keys are not committed. `GEMINI_API_KEY` is read from the environment only.
