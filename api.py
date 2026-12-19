
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from database import (
    get_all_research,
    get_saved_research,
    save_research,
    toggle_saved,
)
from pipeline import run_research_pipeline

app = FastAPI(title="Multi-Agent Research API")
# Allow React frontend to communicate with Python

import os

allowed_origins = [
    origin.strip()
    for origin in os.getenv(
        "FRONTEND_URL",
        "http://localhost:5173",
    ).split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



class ResearchRequest(BaseModel):
    topic: str


@app.get("/")
def home():
    return {"message": "Multi-Agent Research API is running"}



@app.post("/api/research")
def research(request: ResearchRequest):
    if not request.topic.strip():
        raise HTTPException(status_code=400, detail="Research topic cannot be empty")

    result = run_research_pipeline(request.topic)

    research_id = save_research(
        request.topic,
        result["report"],
        result["critic_report"]
    )

    return {
        "id": research_id,
        "topic": request.topic,
        "report": result["report"],
        "critic_report": result["critic_report"],
        "search_results": result["search_results"],
        "scraped_content": result["scraped_content"],
        "report_path": str(result["report_path"]),
    }


@app.get("/api/history")
def research_history():
    return get_all_research()


@app.get("/api/saved")
def saved_reports():
    return get_saved_research()



@app.put("/api/save/{research_id}")
def save_report(research_id: int):
    toggle_saved(research_id)
    return {"message": "Report save status updated"}

