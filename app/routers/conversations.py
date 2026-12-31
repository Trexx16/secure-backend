from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user
from app.models import Conversation, Message, User
from app.schemas import ChatRequest, ConversationCreate, ConversationResponse, MessageResponse

router = APIRouter(prefix="/conversations", tags=["Conversations"])


def get_owned_conversation(
    conversation_id: int,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> Conversation:
    conversation = db.get(Conversation, conversation_id)
    # Same 404 for "missing" and "not yours", so IDs reveal nothing
    if conversation is None or conversation.user_id != user.id:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return conversation


@router.post("", response_model=ConversationResponse, status_code=201)
def start_conversation(
    data: ConversationCreate,
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    conversation = Conversation(user_id=user.id, title=data.title)
    db.add(conversation)
    db.commit()
    db.refresh(conversation)
    return conversation


@router.get("", response_model=list[ConversationResponse])
def list_conversations(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.scalars(select(Conversation).where(Conversation.user_id == user.id)).all()


@router.post("/{conversation_id}/messages", response_model=list[MessageResponse], status_code=201)
def add_message(
    data: ChatRequest,
    conversation: Conversation = Depends(get_owned_conversation),
    db: Session = Depends(get_db),
):
    user_msg = Message(conversation_id=conversation.id, role="user", content=data.message)
    reply = Message(
        conversation_id=conversation.id,
        role="assistant",
        content=f"Placeholder answer to: {data.message}",
    )
    db.add_all([user_msg, reply])
    db.commit()
    return [user_msg, reply]


@router.get("/{conversation_id}/messages", response_model=list[MessageResponse])
def get_messages(
    conversation: Conversation = Depends(get_owned_conversation),
    db: Session = Depends(get_db),
):
    query = select(Message).where(Message.conversation_id == conversation.id).order_by(Message.id)
    return db.scalars(query).all()