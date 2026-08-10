from pydantic import BaseModel
from typing import Optional

class CodeRequest(BaseModel):
    code: str
    language: str = "python"
    full_context: Optional[str] = None

class ExplainResponse(BaseModel):
    explanation: str

class FixResponse(BaseModel):
    fixed_code: str
    issues_found: str
    was_changed: bool

class ChatRequest(BaseModel):
    question: str
    file_content: str

class ChatResponse(BaseModel):
    answer: str