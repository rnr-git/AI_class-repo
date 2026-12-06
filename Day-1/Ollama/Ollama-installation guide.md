# Simple Guide: Installing & Running Ollama on Windows (PowerShell)

## What You Need
* **Windows 10 or 11**
* **8 GB RAM** minimum (16 GB recommended)
* **10 GB** free disk space

---

## 1. Install Ollama
1. Download the installer from [ollama.com/download](https://ollama.com/download) (**Download for Windows**).
2. Double-click `OllamaSetup.exe` and click **Install**.
3. When it finishes, Ollama runs automatically in the background (look for the llama icon in your taskbar).

---

## 2. Check That It Works
1. Press the **Windows Key**, type **PowerShell**, and open **Windows PowerShell**.
2. Run:
   ```powershell
   ollama --version
   ```
   If you see a version number, you're ready!

---

## 3. Download and Chat with a Model
Run this command in PowerShell to download and start `llama3.2` (~2 GB download the first time):

```powershell
ollama run llama3.2
```

* Wait for the download to reach 100%.
* At the `>>>` prompt, type any question and press **Enter**.
* Type `/bye` and press **Enter** to exit.

**Quick one-line question (no chat mode):**
```powershell
ollama run llama3.2 "Explain APIs in 3 bullet points."
```

---

## Useful Commands

| Command | What it does |
| :--- | :--- |
| `ollama list` | Show downloaded models |
| `ollama run <name>` | Start chatting with a model |
| `ollama pull <name>` | Download a model without chatting |
| `ollama stop <name>` | Stop a running model |
| `ollama rm <name>` | Delete a model to free up space |

---

## Quick Fixes
* **`ollama` command not found:** Close PowerShell and open a new PowerShell window.
* **Connection error:** Make sure the **Ollama** app is open (check the Start Menu).
* **Running slow:** Close other heavy apps, or try a smaller model:
  ```powershell
  ollama run llama3.2:1b
  ```
