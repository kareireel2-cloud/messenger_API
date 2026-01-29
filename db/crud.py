from db.models import Message


from typing import Iterable, Sequence

from sqlalchemy import desc, select
from sqlalchemy.orm import Session

from . import models


def create_chat(session: Session, title: str) -> models.Chat:
    chat = models.Chat(title=title)
    session.add(chat)
    session.commit()
    session.refresh(chat)
    return chat


def get_chat(session: Session, chat_id: int) -> models.Chat | None:
    stmt = select(models.Chat).where(models.Chat.id == chat_id)
    return session.scalar(stmt)


def create_message(
    session: Session,
    chat_id: int,
    text: str) -> models.Message:

    message = models.Message(chat_id=chat_id, text=text)
    session.add(message)
    session.commit()
    session.refresh(message)
    return message


def get_last_messages_for_chat(
    session: Session,
    chat_id: int,
    limit: int = 20,
) -> Sequence[models.Message]:


    stmt = (
        select(models.Message)
        .where(models.Message.chat_id == chat_id)
        .order_by(desc(models.Message.created_at))
        .limit(limit)
    )
    messages_desc: Iterable[models.Message] = session.scalars(stmt)

    return messages_desc


def delete_chat(
    session: Session,
    chat_id: int,
) -> bool:
    chat = get_chat(session, chat_id)
    if chat is None:
        return False
    session.delete(chat)
    session.commit()
    return True