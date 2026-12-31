import re

from fastapi import APIRouter

from app.schemas import SummariseRequest, SummariseResponse

router = APIRouter(tags=["Summarise"])


@router.post("/summarise", response_model=SummariseResponse)
def summarise(request: SummariseRequest):
    # Placeholder: use the first few sentences as bullets
    sentences = re.split(r"(?<=[.!?])\s+", request.text)
    bullets = sentences[: request.max_bullets]
    return SummariseResponse(bullets=bullets, bullet_count=len(bullets))