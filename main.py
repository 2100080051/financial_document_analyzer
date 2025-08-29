import os
import uuid
import json
from typing import Optional

from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from crewai import Crew, Process

from agents import make_financial_analyst, get_llm
from task import make_analysis_task
from tools import read_pdf_text


DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(DATA_DIR, exist_ok=True)

app = FastAPI(title="Financial Document Analyzer")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AnalyzeResponse(BaseModel):
    status: str
    query: str
    analysis: dict
    file_processed: str

def run_crew(file_path: str, query: Optional[str] = "") -> str:

    doc_text = read_pdf_text(file_path, max_pages=8)

    analyst = make_financial_analyst(file_path)
    analysis_task = make_analysis_task(analyst, query)

    crew = Crew(
        tasks=[analysis_task],
        process=Process.sequential,
        verbose=True,
        inputs={"doc_text": doc_text},
        manager_llm=get_llm(),
    )

    result = crew.kickoff()
    return str(result)

@app.get("/")
async def root():
    return {"message": "Financial Document Analyzer API is running"}

@app.post("/analyze", response_model=AnalyzeResponse)
async def analyze_financial_document(
    file: UploadFile = File(...),
    query: str = Form(default="Focus on revenue, margins, guidance, and key risks")
):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Please upload a PDF file.")

    file_id = uuid.uuid4().hex
    file_path = os.path.join(DATA_DIR, f"financial_document_{file_id}.pdf")

    try:
        with open(file_path, "wb") as f:
            f.write(await file.read())

        analysis_text = run_crew(file_path=file_path, query=query.strip())


        try:
            analysis_dict = json.loads(analysis_text)
        except Exception:

            analysis_dict = {"raw_text": analysis_text}

        return AnalyzeResponse(
            status="success",
            query=query,
            analysis=analysis_dict,
            file_processed=file.filename,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing financial document: {e}")
    finally:
        if os.path.exists(file_path):
            os.remove(file_path)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
