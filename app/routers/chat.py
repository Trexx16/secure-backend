from fastapi import APIRouter

from app.schemas import ChatRequest, ChatResponse

router = APIRouter(tags=["Chat"])


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    return ChatResponse(answer=f"Placeholder answer to: {request.message}")