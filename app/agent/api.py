from fastapi import HTTPException
from fastapi import APIRouter
from pydantic import BaseModel
from app.agent.risk_agent import answer_question

api_router = APIRouter()

class QuestionRequest(BaseModel):
    question: str

@api_router.post("/ask")
def ask(request: QuestionRequest):
    try:
        return {"answer": answer_question(request.question)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
