from fastapi import FastAPI

from app import models  # registers the tables
from app.database import Base, engine
from app.routers import auth, chat,  health, quiz, summarise, conversations

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Study Backend", version="0.1.0")

app.include_router(health.router)
app.include_router(chat.router)
app.include_router(quiz.router)
app.include_router(summarise.router)
app.include_router(auth.router)
app.include_router(conversations.router)