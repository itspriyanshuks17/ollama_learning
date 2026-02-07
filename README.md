# 🦙 Ollama Installation & Uninstallation Guide

**Run Local LLMs on WSL, Linux, Windows & macOS**

This guide explains how to install and uninstall **Ollama**, a lightweight local LLM runtime, across different operating systems.

---

## 📦 What is Ollama?

Ollama allows you to run large language models (LLMs) like Llama 3, Mistral, Phi-3, etc. locally on your machine with a simple CLI and REST API.

---

## ✅ System Requirements

* Minimum **8 GB RAM** recommended (for small models like `phi3`, `mistral`)
* **16 GB+ RAM** recommended for larger models like `llama3`
* Supported OS:

  * Windows (native)
  * macOS (Intel & Apple Silicon)
  * Linux (Ubuntu, Debian, Arch, etc.)
  * WSL (Ubuntu on Windows)

---

# 🚀 Installation

## 🔹 1. Install Ollama on Windows (Native)

### Method 1: Using Winget (Recommended)

```powershell
winget install Ollama.Ollama
```

### Method 2: Manual Installer

Download and install from:
👉 [https://ollama.com/download](https://ollama.com/download)

Verify installation:

```powershell
ollama --version
```

---

## 🔹 2. Install Ollama on macOS

```bash
brew install ollama
```

Or download the macOS app from:
👉 [https://ollama.com/download](https://ollama.com/download)

Verify:

```bash
ollama --version
```

---

## 🔹 3. Install Ollama on Linux (Ubuntu/Debian)

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Verify:

```bash
ollama --version
```

Start Ollama service:

```bash
ollama serve
```

---

## 🔹 4. Install Ollama on WSL (Ubuntu on Windows)

Inside your WSL Ubuntu terminal:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Verify:

```bash
ollama --version
```

Run a model:

```bash
ollama run llama3
```

---

# 🧪 Quick Test

Run any model:

```bash
ollama run phi3
```

Example:

```text
>>> Explain Docker in one line
```

List installed models:

```bash
ollama list
```

---

# 🌐 Expose Ollama API (Optional – for Web Apps)

To access Ollama running in WSL/Linux from Windows or another machine:

```bash
export OLLAMA_HOST=0.0.0.0:11434
ollama serve
```

Test from browser or PowerShell:

```powershell
curl http://localhost:11434/api/tags
```

---

# 🧹 Uninstallation

## 🔻 Uninstall on Windows

### Winget:

```powershell
winget uninstall Ollama.Ollama
```

### Manual:

* Go to **Control Panel → Programs → Uninstall a program**
* Uninstall **Ollama**

Remove model data (optional):

```powershell
rmdir /s /q %USERPROFILE%\.ollama
```

---

## 🔻 Uninstall on macOS

```bash
brew uninstall ollama
```

Remove models (optional):

```bash
rm -rf ~/.ollama
```

---

## 🔻 Uninstall on Linux

```bash
sudo rm -f /usr/local/bin/ollama
sudo rm -rf /usr/local/lib/ollama
rm -rf ~/.ollama
```

If installed as a service:

```bash
sudo systemctl stop ollama
sudo systemctl disable ollama
```

---

## 🔻 Uninstall on WSL (Ubuntu)

Inside WSL:

```bash
sudo rm -f /usr/local/bin/ollama
sudo rm -rf /usr/local/lib/ollama
rm -rf ~/.ollama
```

(Optional) Reset WSL distro:

```powershell
wsl --unregister Ubuntu
```

⚠️ This deletes the entire WSL environment.

---

# 📁 Default Model Storage Location

Ollama stores models here:

| OS      | Path                    |
| ------- | ----------------------- |
| Windows | `%USERPROFILE%\.ollama` |
| Linux   | `~/.ollama`             |
| macOS   | `~/.ollama`             |
| WSL     | `~/.ollama`             |

---

# 📚 Useful Commands

```bash
ollama list           # List installed models
ollama pull llama3   # Download a model
ollama run mistral   # Run a model
ollama rm llama3     # Remove a model
```

---

# 🧠 Recommended Models

| Use Case       | Model         |
| -------------- | ------------- |
| Low RAM (8 GB) | phi3, mistral |
| General Chat   | llama3        |
| Fast Inference | gemma         |

---

# 🤝 Contributing

Feel free to raise issues or PRs to improve this guide.
