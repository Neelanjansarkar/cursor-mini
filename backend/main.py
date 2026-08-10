from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import CodeRequest, ExplainResponse, FixResponse, ChatRequest, ChatResponse
from pydantic import BaseModel
import ai_service
import file_service

app = FastAPI(title="Cursor-Lite API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class SaveRequest(BaseModel):
    filename: str
    content: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/explain", response_model=ExplainResponse)
def explain(req: CodeRequest):
    try:
        explanation = ai_service.explain_code(req.code, req.language)
        return ExplainResponse(explanation=explanation)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/fix", response_model=FixResponse)
def fix(req: CodeRequest):
    try:
        result = ai_service.fix_code(req.code, req.language)
        return FixResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    try:
        answer = ai_service.chat_about_file(req.question, req.file_content)
        return ChatResponse(answer=answer)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/files")
def get_files():
    return {"files": file_service.list_files()}

@app.get("/api/files/{filename}")
def get_file(filename: str):
    try:
        return {"content": file_service.read_file(filename)}
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="File not found")

@app.post("/api/files/save")
def save_file(req: SaveRequest):
    file_service.write_file(req.filename, req.content)
    return {"status": "saved"}