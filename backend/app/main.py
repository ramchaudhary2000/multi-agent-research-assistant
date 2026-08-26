import os
from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from .workflow import run_research
from .ingest import extract_text

app=FastAPI(title="ResearchOS v2")
allowed_origins = [x.strip() for x in os.getenv("FRONTEND_URLS", "http://localhost:5173,http://127.0.0.1:5173").split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=allowed_origins, allow_credentials=True,
                   allow_methods=["*"], allow_headers=["*"])

class ResearchRequest(BaseModel):
    query:str
    documents:list[str]=[]
    deep:bool=True

@app.get("/api/health")
def health(): return {"status":"ok","version":"2.0"}

@app.post("/api/upload")
async def upload(file:UploadFile=File(...)):
    data=await file.read()
    text=extract_text(file.filename,data)
    return {"filename":file.filename,"text":text,"characters":len(text)}

@app.post("/api/research")
def research(req:ResearchRequest):
    return run_research(req.query,req.documents,req.deep)
