# Cursor-Lite — AI Code Editor

A lightweight AI-powered code editor built with **Monaco Editor** (the same editor engine that powers VS Code and Cursor), **FastAPI**, and the **OpenAI API**. Supports AI-driven code explanation, automated bug detection & fixing, and context-aware chat about the currently open file.

![status](https://img.shields.io/badge/status-active-brightgreen) ![python](https://img.shields.io/badge/python-3.11-blue) ![fastapi](https://img.shields.io/badge/backend-FastAPI-teal)

---

## Features

- **In-browser code editor** powered by Monaco Editor, with syntax highlighting for Python, JavaScript, Java, C, and C++
- **AI-powered code explanation** — select any snippet and get a plain-English breakdown
- **Automated bug detection & fixing** — one click analyzes the open file, flags issues, and rewrites the corrected code directly into the editor
- **File-scoped AI chat assistant** — ask natural-language questions about the currently open file and get answers grounded in its actual content
- **Real file open/save** to a local workspace directory — not just a throwaway textarea

---

## Architecture

```
Frontend (HTML/CSS/JS + Monaco Editor)
            │
            │  fetch (REST, JSON)
            ▼
FastAPI Backend (main.py)
   ├── ai_service.py    → OpenAI API calls (explain / fix / chat)
   ├── file_service.py  → local workspace file read/write
   └── models.py        → Pydantic request/response schemas
```

The frontend never talks to OpenAI directly — every AI call is proxied through the FastAPI backend, which keeps the API key server-side and lets the AI logic (prompt design, response parsing) live in one testable place (`ai_service.py`), separate from routing (`main.py`) and file handling (`file_service.py`).

---

## Tech Stack

| Layer | Technology |
|---|---|
| Editor | Monaco Editor (via CDN) |
| Backend | FastAPI + Uvicorn |
| AI | OpenAI API (`gpt-4o-mini`) |
| Frontend | Vanilla HTML / CSS / JavaScript |
| Language | Python 3.11 |

---

## Project Structure

```
cursor-mini/
├── backend/
│   ├── main.py            # FastAPI app & route definitions
│   ├── ai_service.py       # OpenAI prompt logic (explain / fix / chat)
│   ├── models.py           # Pydantic schemas
│   ├── file_service.py     # Workspace file read/write
│   └── requirements.txt
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
├── workspace/               # Sample files to open/edit in the demo
│   ├── sample.py
│   └── utils.js
├── .env                     # OpenAI API key (not committed)
├── .gitignore
└── README.md
```

---

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/<your-username>/cursor-mini.git
cd cursor-mini
```

### 2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
```

### 3. Install backend dependencies
```bash
cd backend
pip install -r requirements.txt
```

### 4. Add your OpenAI API key
Create a `.env` file in the **project root** (not inside `backend/`):
```
OPENAI_API_KEY=sk-your-key-here
```

### 5. Start the backend
```bash
uvicorn main:app --reload --port 8000
```
Verify it's running at `http://127.0.0.1:8000/docs`

### 6. Start the frontend (in a separate terminal)
```bash
cd frontend
python -m http.server 5500
```

### 7. Open the app
```
http://127.0.0.1:5500
```

---

## How It Works

1. **Explain Selection** — sends the highlighted code (or full file if nothing's selected) to `/api/explain`, which prompts the model to summarize behavior and flag non-obvious logic in plain English.
2. **Fix Code** — sends the full file to `/api/fix`, which prompts the model to return a structured `ISSUES:` / `FIXED_CODE:` response. The backend parses this into JSON, and the frontend replaces the editor content only if a real change was made.
3. **Ask AI** — sends a free-form question plus the full file content to `/api/chat`, so answers are grounded in the actual code rather than generic advice.

All three features route through a single `ai_service.py` module, keeping prompt design isolated from API routing and making it straightforward to swap models or tune prompts later.

---

## Demo

*(Add a screenshot or GIF of the editor here — sidebar with files, Monaco editor in the center, AI panel on the right showing an explanation or fix in action.)*

---

## Possible Extensions

- Side-by-side diff view for the Fix Code feature
- Multi-file project support instead of a flat workspace folder
- Inline "generate code from comment" completion
- Streaming AI responses instead of waiting for the full reply

---

## License

This project was built as a personal learning project for demonstrating full-stack AI integration skills. Feel free to fork and extend it.