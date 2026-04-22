from fastapi import APIRouter
from pydantic import BaseModel
from fastapi.responses import StreamingResponse

from app.services.rag_service import ask, stream

router = APIRouter()

class Query(BaseModel):
    question: str
    session_id: str = "user1"


@router.post("/ask")
def ask_api(query: Query):
    return {"answer": ask(query.question, query.session_id)}


@router.post("/stream")
def stream_api(query: Query):
    def generate():
        for chunk in stream(query.question, query.session_id):
            yield chunk
    return StreamingResponse(generate(), media_type="text/plain")