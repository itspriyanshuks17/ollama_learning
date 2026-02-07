# llm.py
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"

def call_llm(prompt, context=""):
    full_prompt = f"""
You are an AI agent that can use tools.

STRICT RULES:
- If the user asks to read, print, open, summarize, or analyze a file, you MUST respond with ONLY valid JSON.
- Do NOT include any explanation or extra text.
- JSON format must be exactly:
{{"tool": "read_file", "input": "<file_path>"}}

- If no tool is needed, respond with normal text (no JSON).

Context:
{context}

User request:
{prompt}
"""
    res = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": full_prompt,
        "stream": False
    })
    return res.json()["response"].strip()
