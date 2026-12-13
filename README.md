<div align="center">

# 📚 Study_Sphere

**AI-powered intelligent study management and personalised learning platform.**

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2%2B-092E20?style=for-the-badge&logo=django&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-AI%20Service-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)

> **Project Status:** 🚧 Starter architecture & active development — core structure and service entry points are in place while feature modules are being built out.

</div>

---

## ✨ Overview

**Study_Sphere** combines a **Django** web backend with a dedicated **FastAPI** AI microservice to support smart study tracking, personalised recommendations, analytics, and document-grounded learning workflows.

### Core Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Web Backend** | Django, Django Templates |
| **AI Microservice** | FastAPI, Uvicorn, HTTPX |
| **Data & ML** | NumPy, pandas, scikit-learn |
| **Database** | PostgreSQL 16 (Docker) / SQLite (local starter) |
| **Testing** | pytest, pytest-django |

---

## 📁 Project Structure

```text
Study_Sphere/
├── backend/
│   ├── django_app/          # Django web backend (accounts, analytics, quizzes, study_logs, subjects)
│   └── fastapi_ai/          # FastAPI AI service (agents, genai_engine, ml_engine, rag_engine, recommendation)
├── frontend/                # Django templates & static assets (CSS, JS, images)
├── datasets/                # Datasets for analytics and ML experiments
├── trained_models/          # Saved ML model artifacts
├── documents/               # Uploaded / reference learning docs (private files git-ignored)
├── tests/                   # Automated pytest & pytest-django test suite
├── docker/                  # Container-related configuration
├── docker-compose.yml       # PostgreSQL 16 local service definition
├── .env.example             # Environment variable template
└── requirements.txt         # Python dependencies
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/KshitijJaiswal747/Study_Sphere.git
cd Study_Sphere
```

### 2. Create and activate a virtual environment

**Windows (Command Prompt):**
```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies & configure environment

```bash
python -m pip install -r requirements.txt
```

Copy `.env.example` to `.env` and update values as needed:
```bash
# Windows (cmd)
copy .env.example .env

# macOS / Linux / PowerShell
cp .env.example .env
```

*(Optional)* Start PostgreSQL via Docker:
```bash
docker compose up -d
```

---

## ▶️ Running Locally

Open two terminals with your virtual environment activated:

### Start the FastAPI AI Service (Port `8001`)
```bash
python -m uvicorn backend.fastapi_ai.main:app --reload --port 8001
```
- API Root: `http://127.0.0.1:8001/`
- Health Check: `http://127.0.0.1:8001/health`
- Interactive Docs: `http://127.0.0.1:8001/docs`

### Start the Django Backend (Port `8000`)
```bash
cd backend/django_app
python manage.py migrate
python manage.py runserver
```
- Admin / App URL: `http://127.0.0.1:8000/admin/`

---

## 🧪 Running Tests

```bash
pytest
```

---

## 👤 Author

**Kshitij Jaiswal** — [@KshitijJaiswal747](https://github.com/KshitijJaiswal747)
