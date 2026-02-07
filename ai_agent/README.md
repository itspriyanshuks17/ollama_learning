## 🧠 What Is a “Basic AI Agent” (Dev View)

An AI agent =

> **LLM + Memory + Tools + Control Loop**

**Architecture:**

```
User
  |
  v
Agent Orchestrator (Python)
  |—— LLM (Ollama)
  |—— Tools (Calculator, File Reader, Web API)
  |—— Memory (Chat History / State)
  v
Final Answer / Action
```

---

## 🛠️ Tech Stack (Simple & Solid)

* **WSL Ubuntu**
* **Ollama** (local LLM)
* **Python 3.10+**
* (Optional later) FastAPI for web UI

---

## 1️⃣ Setup Project

In WSL:

```bash
mkdir ai-agent
cd ai-agent
python3 -m venv venv
source venv/bin/activate
pip install requests # or pip install -r requirements.txt
```

Make file:

```bash
touch agent.py
```

---

## 2️⃣ Basic LLM Client (Ollama Wrapper)

```python
# llm.py
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"  # or mistral / phi3

def call_llm(prompt, context=""):
    full_prompt = f"""
You are an AI agent. Think step by step and decide whether to use tools.

Context:
{context}

User:
{prompt}

If a tool is needed, respond in JSON:
{{"tool": "calculator", "input": "..."}}

Otherwise, respond normally.
"""
    res = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "prompt": full_prompt,
        "stream": False
    })
    return res.json()["response"]
```

---

## 3️⃣ Add Simple Tools

```python
# tools.py
def calculator(expr):
    try:
        return str(eval(expr))
    except Exception as e:
        return f"Error: {e}"

def read_file(path):
    try:
        with open(path, "r") as f:
            return f.read()
    except Exception as e:
        return f"Error: {e}"
```

---

## 4️⃣ Agent Control Loop (The “Brain”)

```python
# agent.py
import json
from llm import call_llm
from tools import calculator, read_file

memory = []

def run_agent(user_input):
    context = "\n".join(memory[-5:])  # short-term memory
    response = call_llm(user_input, context)

    print("🤖 Raw LLM:", response)

    # Try parsing tool call
    try:
        data = json.loads(response)
        tool = data.get("tool")
        tool_input = data.get("input")

        if tool == "calculator":
            result = calculator(tool_input)
            final = f"Tool result: {result}"
        elif tool == "read_file":
            result = read_file(tool_input)
            final = f"File content:\n{result}"
        else:
            final = response

    except json.JSONDecodeError:
        final = response

    memory.append(f"User: {user_input}")
    memory.append(f"Agent: {final}")

    return final


if __name__ == "__main__":
    print("🧠 AI Agent started (type 'exit' to quit)\n")
    while True:
        user = input("You: ")
        if user.lower() == "exit":
            break
        out = run_agent(user)
        print("Agent:", out)
```

---

## 5️⃣ Run Your AI Agent

Make sure Ollama is running:

```bash
ollama run llama3
```

In another terminal:

```bash
python agent.py
```

Try:

```
You: What is 23 * 19?
You: Read the file README.md
You: Design a basic cloud storage SaaS architecture
```

Congrats 🎉
You now have a **tool-using AI agent**.

---

## 🧩 What You Just Built (Interview-Ready Explanation)

> “I built a basic AI agent using Ollama as a local LLM runtime. The agent has a control loop that interprets user intent, decides whether to call external tools like a calculator or file reader, and then integrates the tool output back into the final response. I also implemented short-term memory for contextual continuity. This architecture is extensible for RAG, web search, and task automation.”

That line alone is 🔥 for interviews.

---

## 🚀 Next Up (Level It Into a Real Project)

We can evolve this into:

### 🔹 Level 2: RAG Agent

Add:

* FAISS / Chroma vector DB
* Your PDFs / notes as knowledge
* Agent answers from your data

### 🔹 Level 3: Web AI Agent

* FastAPI backend
* React frontend
* Ollama as LLM service

### 🔹 Level 4: Autonomous Task Agent

* Agent breaks task into steps
* Executes tools in sequence
* Saves results

---
