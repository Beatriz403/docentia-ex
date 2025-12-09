from pydantic import BaseModel
from typing import Optional, List

class GeneratorRequest(BaseModel):
    topic: str
    level: str
    language: str = 'es'

class UnidadesRequest(GeneratorRequest):
    duration_weeks: int
    objectives: List[str]

class ExamenesRequest(GeneratorRequest):
    questions_count: int
    difficulty: str

class GeneratorResponse(BaseModel):
    id: str
    content: str
    format: str = 'docx'
    created_at: str
