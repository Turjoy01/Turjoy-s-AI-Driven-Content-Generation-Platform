Turjoy's AI-Driven Content Generation Platform

Overview
This app lets users generate high-quality content (blog posts, emails, social posts, product descriptions, press releases, landing page copy, ad copy) using Gemini. Users choose topic/keywords, content type, tone, and word count; the backend calls Gemini and returns content to the frontend for editing and downloading.

Tech Stack
- Frontend: Vanilla HTML/CSS/JS
- Backend: FastAPI (Python), google-generativeai SDK
- Containerization: Docker + docker-compose

Project Structure
- backend/app/main.py: FastAPI app exposing /generate
- backend/requirements.txt: Python deps
- frontend/index.html, styles.css, app.js: UI and logic
- frontend/env.example.js: Frontend API base config
- docker-compose.yml: Runs backend and frontend together

Setup
1) Create .env in project root (copy from .env.example) and set your key:
   GEMINI_API_KEY=YOUR_KEY
   GEMINI_MODEL=gemini-2.5-flash

2) Local (without Docker)
   - Backend
     - Python 3.11+
     - pip install -r backend/requirements.txt
     - On Windows PowerShell:
       $env:GEMINI_API_KEY="YOUR_KEY"; uvicorn backend.app.main:app --reload
     - Backend at http://localhost:8000

   - Frontend
     - Open frontend/index.html directly OR serve statically. To point to a remote backend, create frontend/env.js with:
       window.API_BASE = 'http://localhost:8000';

3) Docker
   - Copy .env.example to .env and set GEMINI_API_KEY
   - docker compose up --build
   - Both Frontend at Backend at http://localhost:8000

Notes
- Never commit real API keys. Use environment variables.
- CORS is enabled for all origins by default; restrict in production.
- To change the model, set GEMINI_MODEL, e.g., gemini-2.5-pro.

Thank you From- Md Mahedi Hasan Turjoy