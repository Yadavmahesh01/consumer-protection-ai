from fastapi import APIRouter
from pydantic import BaseModel
from app.services.database import save_chat
from app.services.rag_chain import ask_llm

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/chat")
def chat(data: ChatRequest):

    response = ask_llm(data.message)

    save_chat("user@email.com", data.message, response)

    return {"response": response}