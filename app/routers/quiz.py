from fastapi import APIRouter

from app.cache import get_cached, set_cached
from app.schemas import QuizQuestion, QuizRequest, QuizResponse

router = APIRouter(tags=["Quiz"])


@router.post("/quiz", response_model=QuizResponse)
def create_quiz(request: QuizRequest):
    key = (request.topic, request.num_questions)
    cached = get_cached(key)
    if cached:
        return cached

    questions = [
        QuizQuestion(number=i, question=f"Placeholder question {i} about {request.topic}?")
        for i in range(1, request.num_questions + 1)
    ]
    result = QuizResponse(topic=request.topic, questions=questions)
    set_cached(key, result)
    return result