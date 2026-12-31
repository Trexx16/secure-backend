from pydantic import BaseModel, ConfigDict, EmailStr, Field


class HealthResponse(BaseModel):
    status: str
    version: str
    timestamp: str


class RequestModel(BaseModel):
    # Trim spaces first, so "    " counts as empty
    model_config = ConfigDict(str_strip_whitespace=True)


# /chat
class ChatRequest(RequestModel):
    message: str = Field(min_length=1, max_length=2000)


class ChatResponse(BaseModel):
    answer: str


# /quiz
class QuizRequest(RequestModel):
    topic: str = Field(min_length=2, max_length=100)
    num_questions: int = Field(ge=1, le=10)


class QuizQuestion(BaseModel):
    number: int
    question: str


class QuizResponse(BaseModel):
    topic: str
    questions: list[QuizQuestion]


# /summarise
class SummariseRequest(RequestModel):
    text: str = Field(min_length=20, max_length=10000)
    max_bullets: int = Field(ge=1, le=10)


class SummariseResponse(BaseModel):
    bullets: list[str]
    bullet_count: int

# auth
class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class UserResponse(BaseModel):
    id: int
    email: EmailStr

class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(max_length=128)


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class ConversationCreate(RequestModel):
    title: str = Field(min_length=1, max_length=100)


class ConversationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str


class MessageResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    role: str
    content: str