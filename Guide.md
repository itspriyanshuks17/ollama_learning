# 🧠 Advanced Developer Guide: Ollama on WSL (Ubuntu)

**Running, Customizing, and Fine-Tuning Local LLMs**

This guide is written from a **developer’s point of view** and covers:

* Running Ollama in production-like setups
* Using Ollama via REST APIs
* Managing models and performance
* Creating **custom models** using Modelfiles
* Fine-tuning / adapting a basic LLM workflow on WSL
* Integrating Ollama into applications

> ⚠️ Note: Training a large LLM from scratch is not practical on a local machine. This guide focuses on **fine-tuning, instruction tuning, adapters, and custom model composition**, which is what developers typically do.

---

## 1️⃣ Architecture Overview (Dev Perspective)

```
[ React / Frontend ]
        |
        v
[ Backend API (Flask / FastAPI / Node) ]
        |
        v
[ Ollama REST API (localhost:11434) ]
        |
        v
[ LLM Models (Llama3 / Mistral / Phi-3) on WSL ]
```

Ollama acts as a **local inference engine + model manager**.
Your application treats it like an **OpenAI-compatible LLM service**.

---

## 2️⃣ Production-Like Setup on WSL

### Expose Ollama to Windows

```bash
export OLLAMA_HOST=0.0.0.0:11434
ollama serve
```

Verify from Windows:

```powershell
curl http://localhost:11434/api/tags
```

---

## 3️⃣ Using Ollama as an LLM API (Developers)

### Example: Python (FastAPI / Flask backend)

```python
import requests

def query_llm(prompt):
    res = requests.post("http://localhost:11434/api/generate", json={
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    })
    return res.json()["response"]

print(query_llm("Design a scalable cloud storage SaaS architecture"))
```

### Example: Node.js

```js
const res = await fetch("http://localhost:11434/api/generate", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    model: "mistral",
    prompt: "Explain microservices in 2 lines",
    stream: false
  })
});
const data = await res.json();
console.log(data.response);
```

---

## 4️⃣ Model Management & Optimization

### List / Pull / Remove Models

```bash
ollama list
ollama pull llama3
ollama rm llama3
```

### Performance Tuning (WSL)

* Prefer **7B or smaller models** for laptops
* Use quantized models where available
* Close memory-heavy apps on Windows
* Check memory:

```bash
free -h
```

---

## 5️⃣ Creating Custom Models with Modelfile (Prompt Engineering at Model Level)

You can create a **custom instruction-tuned model** using a base model + system prompts.

### Example: Modelfile

Create a file named `Modelfile`:

```dockerfile
FROM llama3

SYSTEM """
You are a senior cloud architect AI.
You provide concise, production-ready system design answers.
"""

PARAMETER temperature 0.2
PARAMETER top_p 0.9
```

Build the model:

```bash
ollama create cloud-architect -f Modelfile
```

Run it:

```bash
ollama run cloud-architect
```

This is extremely useful for:

* Domain-specific assistants (DevOps bot, Interview bot, Tutor bot)
* Standardizing responses across your application

---

## 6️⃣ “Training” a Basic LLM with Ollama (Reality for Developers)

Ollama **does not train models from scratch**.
What you can do as a developer:

### ✅ Option A: Instruction Tuning via Prompt + Modelfile

### ✅ Option B: Fine-Tuning using LoRA (External Tools) + Import into Ollama

### ❌ Full LLM training from scratch (not feasible on WSL)

---

## 7️⃣ Fine-Tuning Workflow (Practical Developer Approach)

### Step 1: Prepare Dataset

Example `train.jsonl`:

```json
{"prompt": "What is Docker?", "completion": "Docker is a containerization platform that packages applications with dependencies."}
{"prompt": "Explain REST APIs", "completion": "REST APIs enable communication between services using HTTP and stateless requests."}
```

---

### Step 2: Fine-Tune Using PEFT + LoRA (Outside Ollama)

Example using HuggingFace + PEFT:

```bash
pip install transformers datasets peft accelerate bitsandbytes
```

Python fine-tuning (simplified):

```python
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import LoraConfig, get_peft_model

model = AutoModelForCausalLM.from_pretrained("mistralai/Mistral-7B-v0.1")
tokenizer = AutoTokenizer.from_pretrained("mistralai/Mistral-7B-v0.1")

peft_config = LoraConfig(r=8, lora_alpha=16, target_modules=["q_proj", "v_proj"])
model = get_peft_model(model, peft_config)

# Train on your dataset (trainer code omitted for brevity)
```

Export the fine-tuned model to GGUF format (via llama.cpp).

---

### Step 3: Import Fine-Tuned Model into Ollama

Create a `Modelfile`:

```dockerfile
FROM ./your-finetuned-model.gguf

SYSTEM """
You are a fine-tuned AI assistant for cloud and DevOps.
"""
```

```bash
ollama create custom-llm -f Modelfile
ollama run custom-llm
```

---

## 8️⃣ Versioning & Model Lifecycle (Production Thinking)

| Stage      | Action                         |
| ---------- | ------------------------------ |
| Dev        | Local Ollama + small models    |
| Staging    | Quantized fine-tuned model     |
| Production | Dockerized Ollama + monitoring |

---

## 9️⃣ Dockerizing Ollama (For Deployment)

```bash
docker run -d \
  -p 11434:11434 \
  -v ollama:/root/.ollama \
  ollama/ollama
```

---

## 🔐 10️⃣ Security Considerations

* Never expose Ollama directly to the public internet
* Put your backend API in front of Ollama
* Add:

  * Rate limiting
  * Auth (JWT / API keys)
  * Prompt filtering
  * Logging

---

## 📈 11️⃣ Observability & Monitoring

Track:

* Latency per request
* Token generation time
* Model memory usage
* Failure rates

---

## 🚀 12️⃣ Example Developer Use Cases

* AI-powered **SaaS assistant**
* Internal **DevOps copilot**
* Resume / interview generator
* RAG-based knowledge base (Ollama + Chroma / FAISS)

---

## 🧩 13️⃣ Next-Level: RAG with Ollama (Preview)

```
User → Backend → Vector DB (FAISS/Chroma) → Context → Ollama → Response
```

This turns Ollama into a **domain-aware AI** without heavy fine-tuning.

---

## 🎯 Summary (Developer Takeaway)

* Ollama = **Local LLM runtime + API**
* You don’t train huge LLMs; you **fine-tune, adapt, and compose models**
* Best practice:
  👉 Use **RAG + Modelfile + LoRA fine-tuning**
  👉 Keep Ollama as your inference engine

---

## 🧠 What I Can Give You Next (If You Want)

I can help you build:

* 📦 A **complete GitHub repo**: “AI Chat App with Ollama + React + FastAPI”
* 🧠 A **RAG system** using Ollama + FAISS for your final year project
* 🧪 A **mini fine-tuning pipeline** you can show in interviews

---