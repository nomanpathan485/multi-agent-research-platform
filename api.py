
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from pipeline import run_research_pipeline
from database import create_table, save_research, get_all_research, get_saved_research, toggle_saved
app = FastAPI(title="Multi-Agent Research API")

@app.on_event("startup")
def startup_event():
    create_table()

# Allow React frontend to communicate with Python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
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

    try:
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

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/history")
def research_history():
    try:
        return get_all_research()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/saved")
def saved_reports():
    try:
        return get_saved_research()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.put("/api/save/{research_id}")
def save_report(research_id: int):
    try:
        toggle_saved(research_id)
        return {"message": "Report save status updated"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
