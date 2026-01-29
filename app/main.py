from fastapi import Depends, FastAPI, HTTPException, Query, status
from sqlalchemy.orm import Session

from db import crud
from db.session import Base, engine, get_db

from . import schemas

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Messenger API")

@app.post(
    "/chats/",
    response_model=schemas.Chat,
    status_code=status.HTTP_201_CREATED,
)
def create_chat(
    chat_in: schemas.ChatCreate,
    db: Session = Depends(get_db),
) -> schemas.Chat:
    chat = crud.create_chat(db, title=chat_in.title)
    return schemas.Chat.model_validate(chat)


@app.post(
    "/chats/{chat_id}/messages/",
    response_model=schemas.Message,
    status_code=status.HTTP_201_CREATED,
)
def send_message(
    chat_id: int,
    message_in: schemas.MessageCreate,
    db: Session = Depends(get_db),
) -> schemas.Message:
    chat = crud.get_chat(db, chat_id)
    if chat is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chat not found",
        )
    message = crud.create_message(db, chat_id=chat_id, text=message_in.text)
    return schemas.Message.model_validate(message)


@app.get(
    "/chats/{chat_id}",
    response_model=schemas.ChatWithMessages,
)
def get_chat(
    chat_id: int,
    limit: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
) -> schemas.ChatWithMessages:
    chat = crud.get_chat(db, chat_id)
    if chat is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chat not found",
        )

    messages = crud.get_last_messages_for_chat(db, chat_id=chat_id, limit=limit)
    return schemas.ChatWithMessages(
        chat=schemas.Chat.model_validate(chat),
        messages=[schemas.Message.model_validate(m) for m in messages],
    )


@app.delete(
    "/chats/{chat_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_chat(
    chat_id: int,
    db: Session = Depends(get_db),
) -> None:
    deleted = crud.delete_chat(db, chat_id=chat_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chat not found",
        )