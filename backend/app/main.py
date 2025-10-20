import os
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

import google.generativeai as genai
from dotenv import load_dotenv


# Fallback key provided by user (used only if GEMINI_API_KEY is not set in env)
DEFAULT_GEMINI_API_KEY = "AIzaSyBVSuQ9BcPSLVyYxQikAp5FihskXYfyHHc"


class GenerateRequest(BaseModel):
    topic: str = Field(..., description="Primary topic or keywords")
    content_type: str = Field(..., description="Type of content, e.g., Blog Post, Email")
    tone: str = Field(..., description="Tone or style, e.g., Professional, Casual")
    word_count: Optional[int] = Field(500, description="Approximate word count")


class GenerateResponse(BaseModel):
    content: str


def build_prompt(data: GenerateRequest) -> str:
    wc = f"Approximately {data.word_count} words" if data.word_count else ""
    return (
        "You are an expert marketing and content writer. Generate high-quality "
        f"{data.content_type.lower()} in a {data.tone.lower()} tone. {wc}.\n\n"
        f"Topic/Keywords: {data.topic}\n\n"
        "Requirements:\n"
        "- Be coherent, specific, and actionable.\n"
        "- Use clear sectioning and headings where appropriate.\n"
        "- Avoid generic filler.\n"
        "- Match the requested tone and content type.\n"
    )


def configure_gemini() -> None:
    api_key = os.getenv("GEMINI_API_KEY") or DEFAULT_GEMINI_API_KEY
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not configured")
    genai.configure(api_key=api_key)


load_dotenv()  # load variables from a local .env if present

app = FastAPI(title="Turjoy's AI-Driven Content Generation Platform")


# CORS (adjust origins as needed; default open for local/dev)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/generate", response_model=GenerateResponse)
def generate(req: GenerateRequest) -> GenerateResponse:
    try:
        configure_gemini()
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))

    # Normalize common model aliases (e.g., "gemini2.5flash" -> "gemini-2.5-flash")
    requested = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    alias = requested.strip().lower().replace(" ", "").replace("_", "-")
    alias = alias.replace("gemini2.5flash", "gemini-2.5-flash").replace("gemini2.0flash", "gemini-2.0-flash")
    model = genai.GenerativeModel(alias)
    prompt = build_prompt(req)

    try:
        response = model.generate_content(prompt)
    except Exception as e:  # Library may raise generic exceptions
        raise HTTPException(status_code=502, detail=f"Generation failed: {e}")

    text = getattr(response, "text", None)
    if not text:
        # Some SDK versions return candidates; fallback extraction
        try:
            candidates = response.candidates or []
            text = candidates[0].content.parts[0].text if candidates else ""
        except Exception:
            text = ""

    if not text:
        raise HTTPException(status_code=502, detail="Empty response from model")

    return GenerateResponse(content=text.strip())


if __name__ == "__main__":
    # For local debugging: `python backend/app/main.py`
    import uvicorn

    uvicorn.run("backend.app.main:app", host="0.0.0.0", port=8000, reload=True)

# Serve frontend as static files from the same FastAPI app
static_dir = os.getenv("STATIC_DIR", os.path.join(os.path.dirname(__file__), "static"))
if os.path.isdir(static_dir):
    app.mount("/", StaticFiles(directory=static_dir, html=True), name="static")


