# 🤖 Chat with Gemma + Ollama (FastAPI + Streamlit + Docker)

This project provides a **chat interface for Gemma (via Ollama)** using:

* **[FastAPI](https://fastapi.tiangolo.com/)** → backend API
* **[Streamlit](https://streamlit.io/)** → frontend UI
* **[Ollama](https://ollama.com/)** → runs LLM models locally

It is fully containerized with **Docker Compose**.

---

## 🚀 Features

* Chat with `gemma3:1b` (or any Ollama-supported model)
* Modern **Streamlit chat UI**
* FastAPI backend to interact with Ollama
* Dockerized → one command to run everything
* Model persistence using Docker volumes

---

## 📂 Project Structure

```
.
├── app.py                # Streamlit frontend
├── main.py               # FastAPI backend
├── requirements.txt
├── Dockerfile.api        # Backend build
├── Dockerfile.streamlit  # Frontend build
├── docker-compose.yml
```

---

## ⚡ Getting Started

### 1. Clone repo

```bash
git clone https://github.com/Prashilkumar/ollama-chat.git
cd ollama-chat
```

### 2. Build and start services

```bash
docker-compose up --build -d
```

This starts:

* **Ollama** → on port `11434`
* **FastAPI** → on port `8000`
* **Streamlit** → on port `8501`

### 3. Pull the model (first run only)

Run inside Ollama container:

```bash
docker exec -it ollama ollama pull gemma3:1b
```

✅ The model will be saved to a Docker volume (`ollama_data`) and reused on future runs.

---

## 🖥️ Usage

* **Frontend (Streamlit):**
  👉 [http://localhost:8501](http://localhost:8501)

* **Backend (FastAPI docs):**
  👉 [http://localhost:8000/docs](http://localhost:8000/docs)

* **Example API request:**

  ```bash
  curl -X POST http://localhost:8000/chat \
       -H "Content-Type: application/json" \
       -d '{"prompt": "Hello!", "model": "gemma3:1b"}'
  ```

---

## 🛑 Stopping Services

```bash
docker-compose down
```

* Keeps pulled models (because of the `ollama_data` volume).
* To also remove models:

  ```bash
  docker-compose down -v
  ```

---

## 🔄 Restarting Later

```bash
docker-compose up -d
```

No need to pull the model again unless you want a new one.

---

## 🔧 Customization

### Change Model

Edit `main.py` default:

```python
model: str = "gemma3:1b"
```

Or pass a different model in API request:

```json
{ "prompt": "Hello", "model": "llama3" }
```

### Install New Python Packages

Add them to `requirements.txt`, then rebuild:

```bash
docker-compose build
```

---

## 📌 Requirements

* Docker & Docker Compose installed
* ~5GB disk space (for `gemma3:1b` model)

---

## 📌 Bonus Notes

---

## 🔹 Using a Different Model

If you want to use another model (e.g., `llama3:2b`):

1. **Pull the new model in Ollama:**

```bash
docker exec -it ollama ollama pull llama3:2b
```

* Downloads the model into the **Docker volume** (`ollama_data`) so it persists across restarts.

2. **Update FastAPI default model:**

```python
# main.py
class Query(BaseModel):
    prompt: str
    model: str = "llama3:2b"  # update to your new model
```

* FastAPI will now use the new model by default.
* You can also override this per request by sending the model in the JSON body.

---

